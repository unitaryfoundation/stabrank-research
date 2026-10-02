# Round 7 coordinator report (12 Sept 2026)

Labels: **Verified** (coordinator re-derived), **Plausible**, **Doubtful**, **Refuted**.

Seven routes launched ~18:15 on 12 Sept. Nothing verified yet; this file is filled in as routes report.

## Standing corrections carried into round 7

- R1's Theorem I (round 6) is **False** (the singlet is orthogonal to $\phi\otimes\phi$ for every $\phi$).
- $S(m)$ is Lovitz--Steffan's generic stabilizer rank $\chi_m$; only the exponent $0.49812<1/2$ and the
  values $S(4),S(5),S(6),S(12)$ are ours (R13, corrections C7--C9).
- $\lfloor n/2\rfloor+1$ for $\ket T^{\otimes n}$ is the best explicit *constant* among elementary
  methods, never "the best known bound" ($\tilde\Omega(n^2)$, Mehraban--Tahmasbi).

## Route R21 --- the $T$-count dial (`21-tcount.md`), finished: **cap proved, and the arrow reversed**

- **The dial is right, and robust (Thm A), Verified.** If every $n$-qubit state has $\tau_\epsilon\le m$
  then $\chi_\delta(\ket T^{\otimes m})\ge C(1-(\delta+\epsilon)^2)^22^n/n^2$. Any constant
  $\epsilon<1-\delta$ suffices; Mehraban--Tahmasbi's $4^{-n}$ accuracy is inherited overkill.
- **$\alpha=1/2$ is optimal: no cubic bound through this door (Thm C), Verified by the coordinator
  against the source.** Gosset--Kothari--Wu, arXiv:2411.04790, Theorem 1.1 (Quantum, accepted
  2026-06-20): any $n$-qubit state is preparable to error $\epsilon$ with
  $O(\sqrt{2^n\log(1/\epsilon)}+\log(1/\epsilon))$ $T$ gates and ancillas, **and no Clifford$+T$
  circuit, even adaptive with mid-circuit measurement and unlimited ancillas, uses asymptotically
  fewer** (their Thm 4.1). So the brief's hope of $\tau=\tilde O(2^{n/3})$ is *refuted*, and the MT
  reduction cannot prove $\omega(m^2)$ even with a perfect hardness certificate.
- **Corrections carried (Verified):** the cited paper is Low--**Kliuchnikov--Schaeffer**
  (arXiv:1812.00954), not "Low--Kim--Sanders"; their printed $\Omega(\sqrt{N\log N\log(1/\epsilon)})$
  should read $\Omega(\sqrt{N\log(1/\epsilon)})$ (GKW fn. 6, confirmed with Schaeffer).
- **The record is not $\tilde\Omega(m^2)$ but $\Omega(m^2/\log^2m)$, Verified** (GKW fn. 8). Both MT
  ingredients are simultaneously tight, so the method's final word is $\Omega(m^2)$, attainable only
  if $\chi_\delta(\mathrm{Haar})=\Omega(2^n)$ (Question R21.1).
- **Ancillas are free for stabilizer rank but worthless in the information budget (Thm D), Plausible.**
  By Pauli-based compilation the number of $n$-qubit states reachable with $k$ $T$ gates, *any* number
  of ancillas and postselected Pauli measurements is $\le2^{2k(k+n)+O(k+n)}$, independent of the
  ancilla count (Beverland--Campbell--Howard--Kliuchnikov Thm 5.3). The brief's counting argument for
  a three-way SELECT--SWAP was wrong; $k=\tilde O(2^{n/3})$ sits a factor $2^{n/6}$ inside the
  forbidden region. **Refuted, and this also kills the "better ensemble than Haar" idea**: a $k$-$T$
  ensemble supplies only $2k(k+n)$ bits against the $\tfrac12Mn^2$ the union bound needs, giving
  $M=O(1)$ at $k=\Theta(n)$.

### **THE REVERSAL --- Dicke states are a route to the magic state, not a side-study** (Thm E, Cor. E.1)

- **Theorem B, Verified.** $\chi_\delta(\ket T^{\otimes m})=\max\{\chi_\delta(\phi):\phi$ preparable
  by Clifford $+\,m$ $T$ gates with ancillas$\}$: $\ket T^{\otimes m}$ *is* the hardest $m$-$T$-gate
  state, with zero slack. Hence "find a better family than Haar" is not a strategy, it is the
  conjecture --- but read as a **transfer principle** it is a tool.
- **Theorem E (transfer), Verified.** $\chi_\delta(\ket T^{\otimes m(n)})\ge\chi_{\delta+\epsilon}(\psi_n)$
  for any family with $\tau_\epsilon(\psi_n)\le m(n)$.
- **Corollary E.1, Verified arithmetic.** Bärtschi--Eidenbenz prepare $D^n_k$ with $O(kn)$ gates and no
  ancillas, so $\tau_\epsilon(D^n_k)=O(kn\log(kn/\epsilon))=\tilde O(kn)$. Therefore
  $$\chi_{\delta'}(D^n_k)=\Omega_k(n^k)\ \Longrightarrow\ \chi_\delta(\ket T^{\otimes m})=\tilde\Omega(m^k/k^k),\quad m=\tilde\Theta(kn).$$
  **$k=2$ reproduces exactly the current world record $m^2$; $k=3$ beats it (cubic); $k=n/2$ with
  $2^{\Omega(n)}$ gives $2^{\tilde\Omega(\sqrt m)}$, superpolynomial.** That MT's record is precisely
  what the $k=2$ Dicke layer would give is a striking consistency check, and it says the Dicke ladder
  is the natural way up.
- **This reverses round 6's R14.** R14 was right that MT's *hardness engine* does not transplant
  **to** $D^n_k$; the arrow runs the other way, from $D^n_k$ **to** $\ket T$, and that direction needs
  only a small $T$-count, which Dicke states have. R14's fidelity cap constrains the other direction
  only ($F(\ket T^{\otimes m})\ll F(D^n_k)$ at $m=\tilde\Theta(kn)$, so it is satisfied with room).
- **The one missing ingredient, and the round's new priority (Problem R21.2).** Every lower-bound
  mechanism the programme owns is an **exact**-rank argument. A projector with
  $\Pi(\mathrm{STAB})\subseteq\mathrm{STAB}\cup\{0\}$ gives
  $\chi_\delta(\Pi\psi)\le\chi_{\delta'}(\psi)$ with $\delta'=\delta\lVert\Pi\psi\rVert^{-1}$, so an
  $n$-step mechanism amplifies $\delta$ exponentially. **Make one super-linear Dicke bound
  $\delta$-robust, and the magic-state record moves.** Note also the cheaper prize: a robust
  $\chi_\delta(D^n_2)=\Omega(n^2)$ would *re-prove* the world record by a completely elementary,
  explicit route with no Haar measure and no synthesis theorem.

## Route R17 --- universal linear bound (`17-universal-phi.md`), finished: **THEOREM**

> **For every non-stabilizer single-qubit $\ket\phi$ and every $n$, $\chi(\ket\phi^{\otimes n})\ge\lfloor n/2\rfloor+1$.**

**Verified by the coordinator, every step.**

- **The idea (Verified, and it is the right one).** Lemma~\ref{lem:sep} of the paper
  (projection--separation) is valid for **every** Lagrangian $L_0$, but rounds 3--6 always took
  $L_0=L_Z$. The four Paulis on which the two-qubit device fails are exactly the *uniform* ones,
  $\pm I,\pm X^{\otimes n},\pm Y^{\otimes n},\pm Z^{\otimes n}$; for **even** $n$ all four lie in the
  GHZ Lagrangian
  $$L_{\mathrm{GHZ}}=\{(a,b):a\in\{0^n,1^n\},\ \lvert b\rvert\ \text{even}\}=\langle Z_1Z_2,\dots,Z_{n-1}Z_n,X^{\otimes n}\rangle .$$
  So choose $L_0=L_{\mathrm{GHZ}}$: the bad case is not solved, it is **avoided**. I checked
  $L_{\mathrm{GHZ}}$ is Lagrangian ($n$ independent generators, $Z_iZ_{i+1}$ anticommutes with
  $X^{\otimes n}$ on two qubits hence commutes, $\lvert L\rvert=2^n$) and that every $q\notin
  L_{\mathrm{GHZ}}$ is non-uniform (if $a\notin\{0^n,1^n\}$ immediately; if $a\in\{0^n,1^n\}$ then
  $\lvert b\rvert$ odd forces $b\notin\{0^n,1^n\}$, so the Pauli mixes two letters).
- **The branches (Verified).** Non-uniform $q$: round 6's Corollary 11.3(i) gives the cost-free
  two-qubit step $\chi(\Pi_{\epsilon W_q}\phi^{\otimes n})\ge\chi(\phi^{\otimes(n-2)})$. Support
  branch: the $L_{\mathrm{GHZ}}$-basis overlaps are $c^{\lvert x\rvert}\pm c^{n-\lvert x\rvert}$ and
  cannot both vanish ($c\ne0$), so $\lvert\mathrm{supp}\rvert\ge2^{n-1}$. Hence
  $\chi(\phi^{\otimes n})\ge\min(2^{n-1},1+\chi(\phi^{\otimes(n-2)}))=1+\chi(\phi^{\otimes(n-2)})$ for
  even $n$; odd $n$ by monotonicity $\chi(\phi^{\otimes n})\ge\chi(\phi^{\otimes(n-1)})$ (contract
  with a one-qubit stabilizer state of nonzero overlap).
- **A correction to round 6 (Verified).** $Z^{\otimes n}$ is also a bad Pauli; round 6 missed it
  because $Z^{\otimes n}\in L_Z$, so it never arose. Harmless, but the statement of Cor. 11.3 must
  say four Paulis, not two.
- **Proposition (symmetric obstruction), Plausible, exhaustive for $k\le4$.** A $k$-qubit stabilizer
  $\ket\lambda$ pairs with a symmetric product state only through its symmetric part
  $f_\lambda(t)=\sum_jA_jt^j$, $A_j=\sum_{\lvert x\rvert=j}\overline{\lambda_x}$: either
  $f_\lambda\equiv0$ (then $\ket\lambda$ kills *both* terms --- this is the singlet, and it is exactly
  why round 6's Theorem I was false), or the amplitude ratio $c$ is a root of $f_\lambda$, hence
  algebraic of degree $\le k$ over $\Q(i,\sqrt2)$. **So raising $k$ can never fix the residual case:
  for transcendental $c$ no $k$ works at all.** This is why avoiding the bad Paulis was necessary.
- **Novelty, Verified against the source.** Lovitz--Steffan Corollary 3.3 gives
  $\chi(\psi^{\otimes n})=\Omega(n/\log_2n)$ for any non-stabilizer qubit state --- **sublinear**, and
  the constant degenerates as the Bloch vector approaches the equator. PSV and Labib are $\ket T$
  only; Mehraban--Tahmasbi needs an injectable magic state. **This is the first linear lower bound
  for all non-stabilizer qubit states, uniform in $\ket\phi$, with an explicit constant**, and it
  subsumes round 6's Theorem H and closes the open problem at the end of $\S7$ of the paper.
- **Caveat to state in the paper (coordinator).** Lovitz--Steffan Theorem 3.4 gives a *robust*
  bound $\chi_\delta(\psi^{\otimes n})\ge\sqrt n/(2\log_2n)$ for a $\psi$-dependent $\delta>0$;
  ours is exact-rank only. In the light of R21 that is the dimension that now matters, so the
  comparison must be made explicitly in both directions. **Note also the datum for R22: the robust
  record for a tensor power of a qubit state is only $\sqrt n/\log n$.**
- Drop-in LaTeX: `attacks/round7/17-universal-phi.tex` (compiles against the paper's preamble);
  verification `scripts/r17_universal.py`, 0 failures out of $8064$ Pauli/sign/state combinations
  and $0/480$ on an independent end-to-end check of the contraction.

## Route R19 --- $\eta$ versus $\epsilon$ (`19-eta-vs-eps.md`), finished: **the barrier, unified --- and one new degree of freedom**

- **Theorem 1 (merge-augmented Efficiency Principle), Verified.** Rounds 1--6 used R2's principle at
  half strength. What it bounds is the number of terms *lost*, and a term is lost in two ways: it is
  annihilated, **or several terms merge onto the same ray of the image and their coefficients are
  summed**. One line, and nobody used it. This is a real new degree of freedom.
  **CORRECTION (R19's own final report, and it withdraws a coordinator claim).** I told the user and
  routes R18/R22 that merging is norm-preserving and therefore automatically robust. **That is
  false.** The norm ratio $\nu$ does not distinguish kills from merges, and the marginalisation that
  produces the merges of $\S3$ has norm exponent $\beta=\Theta(n)$. The repair is that on the
  one-point decomposition the *restriction* $\bra{0^t}_S$ kills exactly what $\pi_S$ merges, with the
  same $\eta$ and optimal $\beta$ --- so the table should be read as a statement about restrictions.
- **Proposition 6', Proved (the first genuine instance of $\eta>\epsilon$).** The cheapest map that
  exists, coordinate deletion $\pi_S=\bra+^{\otimes\epsilon n}_S\otimes I$, **kills nothing at all**
  and yet merges: on $W_m\otimes W_m$ it gives $\alpha=2$ unconditionally against an
  optimal-length decomposition, and on the one-point decomposition of $D^n_k$ it gives $\alpha=k$ ---
  the conjectured truth. Round 6's killing mechanisms gave $\alpha=0.176$ on the same targets.
- **Theorem 4 (the barrier), Plausible and decisive.**
  $\eta^\ast(\epsilon,r,n)=\Theta(\epsilon n/r)$, hence $\eta^\ast>\epsilon\iff r=\Theta(n)$.
  The lower bound is an **adaptive** greedy construction: for any $r$ Lagrangians there is an
  isotropic $M$ of dimension $t\le\lceil n/2\rceil$ and a sign pattern killing $t$ of them --- so the
  quantifier order does matter, round 6's Fact 5 was an obliviousness artefact, and adaptivity beats
  it by $2^{(1-\epsilon)n}$ --- but it buys exactly the factor $n/r$. The upper bound is a
  description-length argument: a mechanism family defeats a random configuration only if
  $\log_2\lvert\mathcal F\rvert\ge\epsilon r\log_2(1/p_0)$, and the family of *all* cost-$\epsilon n$
  mechanisms has $2\epsilon n^2+\epsilon n$ bits. **Corollary 5.3 re-derives four of round 6's ad hoc
  barriers as instances of one inequality: every mechanism family of rounds 1--6 has $O(n\log n)$
  bits of adaptivity against a requirement of $\Omega(n^2)$.** This explains, at last, why every
  elementary bound in the literature sits at $n/2$.
- **Proposition 7, Verified (and it must be attributed).** For any subspace $\mathcal V$ spanned by
  stabilizer states, $\dim\mathcal V=d$, a generic $v\in\mathcal V$ has $\chi(v)=d$ and *every*
  optimal decomposition spans $\mathcal V$. Proof is the "not a finite union of proper subspaces"
  argument. **This is round 6's Theorem A, which R13 already identified as Lovitz--Steffan
  Prop. 5.3; the generalisation to arbitrary $\mathcal V$ plus the rigidity clause (ii) is what is
  new.** Corollary: a generic state on the radius-$2$ Hamming ball has $\chi=\binom n2+n+1$ exactly
  (upper bound by the point masses $\delta_x$, which are stabilizer states). The programme's most
  rigid target, with a *known* quadratic rank --- and the merge mechanism still fails on it
  ($\eta=O(\epsilon^4)$, Prop. 8). **So the failure of $\eta>\epsilon$ is not ignorance of $\chi$ and
  not genericity of the Lagrangians: it is capture degree $\ge2$.**
### R19 $\S10$ --- the approximate category, and a refinement that matters more than the barrier

- **Two exponents (Proved).** Besides $\alpha=\ln(1-\eta)/\ln(1-\epsilon)$ there is a **norm exponent**
  $\beta=\ln\nu/\ln(1-\epsilon)$ with $\nu=\lVert\Pi\psi\rVert/(\lVert\Pi\rVert_{\mathrm{op}}\lVert\psi\rVert)$.
  Error amplification telescopes exactly to $(n/n_0)^\beta$, giving
  $\chi_\delta(\psi_n)\ge c\min(n^\alpha,(\delta_0/\delta)^{\alpha/\beta})$: full strength precisely in
  the window $\delta\le\delta_0n^{-\beta}$.
- **Theorem R4 (Proved): $\nu=1\Rightarrow\eta=0$.** A mechanism cannot both preserve the norm and
  lose terms. **So constant-$\delta$ bounds are unattainable by any mechanism of this type, and
  Problem R21.2 as I stated it is impossible.**
- **Theorem R6 (Proved), and this is the important one: constant $\delta$ is not needed.**
  $\tau_\epsilon(D^n_k)$ is *logarithmic* in $1/\epsilon$, so taking the synthesis accuracy and the
  robustness together at $\delta=\Theta(n^{-\beta})$ costs only a $\log n$ factor in $m$ and still
  yields $\chi(\ket T^{\otimes m})=\tilde\Omega(m^k)$ **for the exact rank** --- cubic at $k=3$, which
  still beats the exact-rank record $\Omega(m^2/\log^2m)$. **The requirement is therefore not
  $\delta=\Omega(1)$ but $\beta=O(1)$, i.e. $\nu=\Omega(1)$: a polynomially small $\delta$ suffices.**
  This is a large reduction in what the programme has to prove, and it supersedes my instruction to
  R18/R22 to aim at constant $\delta$.
- **Theorem R5 + numerics.** Affine restrictions have $\beta=k/2$ (measured $1.505$ at $k=3$, flat in
  $t$); $\ket+$-contractions and Pauli-code projections onto $\Theta(n)$-dimensional codes have
  $\beta=\Theta(n)$ (measured $92$--$105$ at $n=400$). **Operational rule: robust mechanisms must be
  built from restrictions and Cliffords only.** Note the consequence for R17/round-6's cost-free
  contraction device: it is a contraction, so it is in the $\beta=\Theta(n)$ class and gives nothing
  robust --- consistent with R17's bound being exact-rank only.
- **On $D^n_3$ the barrier, not robustness, binds:** capture degree rises to $6$ against spread
  pairings of the weight-3 shell, so $\eta=O(\epsilon^6)$.
- **Verdict: closed for every configuration-universal mechanism.** The two surviving escapes:
  L19.1, an accounting that uses the *amplitudes* $c_l$ (e.g. charging surviving terms fractionally
  by the mass they carry) rather than counting lost terms; and L19.3, a one-shot ($N=O(1)$) argument,
  the only shape compatible with constant $\delta$.

## Route R16 --- generic stabilizer rank (`16-generic-rank.md`), in progress: **NEW RECORD**

- **$S(10)\le29$ with a fully verified certificate, and $\le27$ claimed.** Hence
  $\chi(\phi^{\otimes m})\le2^{0.48580m}$ for every single-qubit $\phi$ and $\chi(D^n_k)\le2^{0.48580m}$
  for every $k$ (and $0.47549$ if $27$ survives verification), improving Lovitz--Steffan Prop. 5.2's
  exponent $1/2$. Certificate checked independently: $29$ stabilizer terms, linearly independent
  (least singular value $0.69$), every Dicke layer and a random symmetric state fitted to residual
  $\le7\cdot10^{-15}$, control residual $0.984$.
- **Bookkeeping correction, Verified.** The round-7 brief's "$0.49812$" was already not the record:
  round 6's own `05-computation.md` has $S(10)\le31$, i.e. $0.49542$. My brief was wrong.

## Route R18 --- equations (`18-equations.md`), finished: **the whole toolkit is capped by tensor rank**

- **Theorem 4 (Local Rank Barrier), Verified --- I re-derived it in one line.** Let
  $A:V\to\mathrm{Hom}(\mathcal B,\mathcal C)$ be linear with $\mathrm{rank}\,A$ invariant under the
  local group $\prod_jGL(V^{(j)})$ of a qubit partition, and $\rho=\max_{s\in X_n}\mathrm{rank}\,A(s)$.
  Then $\mathrm{rank}\,A(\psi)\le R_m(\psi)\,\rho$, so the flattening bound
  $\chi\ge\mathrm{rank}\,A(\psi)/\rho$ certifies **at most the tensor rank of $\psi$**. *Proof:* write
  $\psi$ as $R_m$ product terms; each is $g\cdot e_{0^n}$ with $e_{0^n}$ a stabilizer state, so has
  $\mathrm{rank}\,A\le\rho$; rank is subadditive. $\square$
- **Consequences, Verified.** $R(\ket T^{\otimes n})=1$ --- **a magic state is a rank-one tensor**, so
  every flattening certifies $\chi\ge1$. And $R_m(D^n_k)\le n+1$ for every $k$, $m$ and partition, by
  interpolating $\bigotimes_j\sum_at^aD^{\lvert B_j\rvert}_a=\sum_kt^kD^n_k$ at $n+1$ values of $t$.
  **This covers every flattening, Koszul flattening, Young flattening, Landsberg--Ottaviani bundle
  map, and any direct sum or maximum of these over any set of partitions.** The route I described as
  highest-risk-highest-reward is closed, with proof.
- **Corollary R.1, Verified.** The excess singular values are *exactly zero*, so the barrier is
  robust: lowering the threshold from constant $\delta$ to $n^{-O(1)}$ or to $0$ adds nothing.
  Amortising to $\psi^{\otimes k}$ does not escape either.
- **Theorem R (robust flattening bound), Verified as the correct form.**
  $\chi_\delta(\psi)\ge\frac1\rho\#\{i:\sigma_i(A\psi)>K\delta\}$ with
  $K=\max_{\lVert v\rVert=1}\lVert A(v)\rVert_{\mathrm{op}}$, by Weyl's inequality at $i=r\rho+1$,
  $j=1$. This is the statement I asked for; it is free and sharp, and it is one-shot in R19's sense.
  It is now available to the programme even though R18 found no $A$ to feed it.
- **My "most promising candidate" was wrong, and the correction is instructive.** I told R18 that the
  characteristic-function/Weyl flattening should have low rank on stabilizer states because the
  characteristic function is supported on a Lagrangian coset. **False:** for a graph state
  $L=\{(a,\Gamma a)\}$, so $M[a,b]=\mathrm{tr}(X^aZ^b\rho)$ is a **signed permutation matrix of full
  rank $2^n$**. Support on a Lagrangian is *maximal*-rank sparsity, not low-rank. Exhaustive at
  $n=3,4$: ratio exactly $1$, and the same for every bipartite reshaping and every linear surrogate.
- **Lemma 11 explains why every naive candidate had ratio exactly $1$:** anything built functorially
  from $V$ has constant rank on $V\setminus0$ by $GL(V)$-equivariance; Theorem 4 is the same statement
  for the local group. Not bad luck.
- **New: the first computed equations of the stabilizer variety (Plausible, machine-checked).**
  $\alpha(n)=\mathrm{initdeg}\,I(X_n)$ satisfies $\alpha(n+1)\le\alpha(n)$, and the explicit sextic
  $$F_{x,y}(\psi)=\psi_x\psi_y(\psi_x^4-\psi_y^4)\in I(X_n)_6\quad\text{for all }n,\ x\ne y$$
  **(Verified by hand: a stabilizer state has $\psi_x=c\,i^{a}$ on its support and $0$ off it, so
  $\psi_x^4=\psi_y^4=c^4$ whenever both are nonzero).** Computed $\alpha(1)=\alpha(2)=\alpha(3)=6$ and
  $I(X_4)_d=0$ for $d\le4$: **the stabilizer states lie on no quintic**, so nothing of degree $\le4$
  distinguishes a stabilizer state from a generic one, and (Prop. 6) every useful flattening has
  $\rho\ge5$. Also $\beta_1=6$, $24<\beta_2(2)\le101$, $\beta_3(2)=H(2)=1500$: certificate degree
  grows fast in $r$.
- **The other two structural barriers, Verified.** No border phenomenon ($\Sigma_r$ is a finite union
  of linear spaces, hence closed, so $\underline\chi=\chi=$ cactus rank) --- degeneration gives
  nothing, but equations lose nothing either. Apolarity is **vacuous**: for finite reduced $X$ every
  subscheme is a subset, so the apolarity lemma *is* the definition of $\chi$; all its classical power
  comes from non-reduced schemes and needs $\dim X>0$. Dimension counting is blind to specific points.
- **Verdict: a large branch of the search space removed with proof, including the branch I flagged as
  most promising, and replaced by a narrow arithmetic specification (Question R18.1): a
  non-$GL$-natural, Clifford-covariant $A$ with $\rho\ge5$. R18's own assessment, which I share, is
  that this is not close.**

## Coordinator observation (Verified): why every certificate so far gives exactly $m^2$

Combining R19's Prop. 7 with R21's transfer principle explains the recurrence of the exponent $2$.
Every hardness certificate the programme or Mehraban--Tahmasbi possesses is of the form *"$\psi$ is
generic in a $d$-dimensional stabilizer-spanned subspace, hence $\chi(\psi)=d$"* (R19 Prop. 7).

**CORRECTION (R20's flag F-11, and I accept it).** I first asserted that such a $\psi$ has $T$-count
$\tilde\Theta(\sqrt d)$. The *upper* bound $\tilde O(\sqrt d)$ is **not** available for $d<2^n$:
Gosset--Kothari--Wu is a statement about arbitrary $n$-qubit states ($d=2^n$), and the best sparse
preparation result in `literature/` gives only $\tilde O(\min\{s,n^{3/4}\sqrt s\})$. R20 was right to
demote that half to a heuristic in the paper.

**But the barrier only needs the other half, and that half is a theorem.** Feed R21's ancilla-free
counting theorem (Beverland--Campbell--Howard--Kliuchnikov Thm 5.3: the number of $n$-qubit states
reachable with $k$ $T$ gates, *any* number of stabilizer ancillas and postselected Pauli measurements
is at most $2^{2k(k+n)+O(k+n)}$) against a net of the unit sphere of a $d$-dimensional subspace,
which needs $(c/\epsilon)^{2d-2}$ points:
$$2k(k+n)+O(k+n)\ \ge\ (2d-2)\log_2(c/\epsilon).$$
At constant $\epsilon$ this gives $k=\Omega(\sqrt d)$ whenever $d\ge n^2$. Hence:

> **Proposition (coordinator, Proved).** Let $\mathcal V$ be a stabilizer-spanned subspace with
> $d=\dim\mathcal V\ge n^2$, and let $\psi$ be generic in $\mathcal V$. Then $\chi(\psi)=d$ and
> $\tau_{1/3}(\psi)=\Omega(\sqrt d)$, so $\chi(\psi)=O(\tau(\psi)^2)$. **Every generic-subspace
> certificate, fed through the transfer principle, yields at most $O(m^2)$ --- whatever the
> subspace.** ($d\ge n^2$ covers every case of interest: the radius-$k$ Hamming ball has
> $d=\Theta(n^k)$.)

So the transfer principle returns $\chi=d=O(m^2)$ **every time**.

**CORRECTION (R22 $\S7$, and it is right).** I went on to draw a dichotomy --- *either $D^n_k$ behaves
like a generic element of its span, in which case the Proposition caps it at $m^2$, or it is
atypically hard for its $T$-count*. **The first horn is a non sequitur.** The Proposition needs
$\tau=\Omega(\sqrt d)$, which follows from the state being *generic*, not from its merely having the
same rank as a generic state. $D^n_k$ is the **least** generic point of its span --- the unique
$S_n$-invariant vector in it --- so it inherits nothing. Cheap-and-hard is not a contradiction, and
$\ket T^{\otimes m}$ is the extreme instance of it ($\tau=m$, rank conjecturally $2^{\Omega(m)}$):
cheap-and-hard is what the Bravyi--Gosset conjecture *asserts*. **So the Proposition is a barrier on
the certificate technique, not a constraint on $D^n_k$**, and the correct organising question is
R15's, namely whether $c^\ast_k>0$ for some $k\ge3$.

> **Beating quadratic therefore requires an explicit state whose rank exceeds the square of its
> $T$-count.** Dicke states at layer $k\ge3$ are the only known candidate: $\tau_\epsilon(D^n_k)=\tilde O(kn)$
> while Conjecture H predicts $\chi(D^n_k)=\Theta_k(\binom nk)\approx n^k\gg(kn)^2$. Equivalently,
> $D^n_k$ is conjecturally *as hard as a generic state of its own subspace* while being
> exponentially cheaper to prepare than one --- it is the all-ones vector of that subspace, the most
> structured point in it, not a generic one. **That is the entire content of the programme's
> remaining hope, and R15's test of whether $\chi(D^n_3)=o(n^3)$ decides it.**

## Route R20 --- papers (`20-papers.md`), twelve passes; **Dicke declared stable**

**wstate 25pp, dicke 59pp, barriers 23pp**, all clean. Passes 11--12 imported R23's determinant
theorem (`thm:detbound`, re-derived with $\det M\ge1$ checked over $4000$ random families, zero
violations), `prop:chainstar`, the $\xi$/$1/F$ split with `rem:xivsF`, `prop:layerexclusion` citing
Fattal--Cubitt--Yamamoto--Bravyi--Chuang, $\rho_2$ and $\rho_1$ as proved propositions (per-dimension
table recomputed and matching R28 digit for digit), and the `conj:capC` / `prob:flatH` pair.
**`prop:lambdaplus` reproved from the three-qubit rigid subspace, so $\Xi(r)\ge(r/2)^{1.263}$ is off
the critical path entirely.**

**A knock-on R20 caught that everyone else would have missed:** `prop:steiner`'s asymptotic
$2^{-1.24k}$ came from $S(9)\le24$; with $S(10)\le24$ the exponent is $0.45850$ and re-optimising
$\min_\sigma\sigma(c-H(1/\sigma))$ gives $\mathbf{2^{-1.4185k}}$ at $\sigma\approx3.7$.

**Register.** Cleared: the whole straightening group, the Gauss-sum step, $S(10)$, the $\Xi$ bound,
the $\rho_2$ classification. Pending: `prop:layerexclusion` (and the $k\le4$ exclusions resting
entirely on it), $\rho_3,\rho_4$, `thm:rank2k3` ($v\le9$), $S(12)\le63$ (no longer load-bearing).

## Route R20 --- passes one to ten

**Final: wstate 25pp, dicke 56pp, barriers 21pp**, all clean. Pass 10 handled the two defects R26 and
R28 found:
- **Line-871 lemma deleted** and replaced by a proved `lem:hulldim`, with the false version kept
  visible as "the natural mistake" and both counterexamples. `prop:rank2` repaired by convexity
  ($\lvert E\rvert\le\sum_i\binom{d_i+2}2\le\binom{d-c+3}2$); `prop:rank2general` added for the
  non-common-support case the theorem had claimed but never proved; **`thm:rank2k3` demoted to a
  computer-verified proposition with $v\le9$ in the statement**, the old analysis deleted, and
  `prob:tiles` now records that proving $M_3(2)=20$ in general is itself open for want of a
  $3$-uniform analogue of `lem:hulldim`. R20 reproduced every counterexample before editing.
- **`prob:flatH` retracted and restated for odd layers**, with `prop:cap3231` carrying the full proof
  in exact rational arithmetic (ratio $32/31=1.032258064516129$), the odd/even mechanism rather than
  just the counterexample, and `conj:capC` recording $C\ge32/31$ against the $C\le17/16$ prediction.
- **A good observation of its own:** `thm:master` is **exactly tight** on the refuting family
  ($\lambda_{\min}=31/32$ gives $M\ge31/(32F)$, matching the capture computation at
  $\mathrm{cap}_M=1$), so that family *calibrates* the conditioning method rather than refuting it ---
  **the mirror image of the path basis.** Cross-checked against `thm:multiplicity`, which gives
  average multiplicity $1+(M-1)/32$, exactly matching.
- Placement call made and justified (proof in Dicke, cited from barriers), plus the constant fix, the
  path-basis perturbation argument, Rödl for Keevash, and the $\ket0$-padding reason for
  `cor:boundeddim`.

**Register now separates cleared from pending.** Pending: R23's straightening group, R16's $S(10)$
certificate and the $0.48580$ exponent, and the Gauss-sum step behind the fidelity-maximiser
classification. Newly conditional: `thm:rank2k3` ($v\le9$).

## Route R20 --- passes one to eight

**Final state: wstate 25pp, dicke 52pp**, both 0 errors / 0 warnings / 0 bad boxes / 0 undefined refs,
pure ASCII. Passes 5--8 added Dicke $\S5.5$ `sec:straighten` (`thm:straighten`, the non-circularity
note, `cor:straightpath` reconciling the path basis, `cor:lambdatable` with the $\beta<k/2-1$
criterion, `rem:lambdameasured` carrying the measurements with **no value of $\beta$ stated
anywhere**), `prop:noshortchain`, `thm:multiplicity`, and the closing paragraph on $\Lambda^+$ as the
first self-equivalent mechanism whose definition mentions no magic state, no target and no mechanism.

**A fifth correction to my own instructions, caught by R20 (Verified).** I told it that R23's
multiplicity theorem should *absorb* both `thm:disjointrobust` and `cor:cluster`. **It does not
absorb `cor:cluster`(ii):** two terms sharing a support have average multiplicity exactly $2$, so the
multiplicity criterion (threshold $2$) is vacuous on them, while `cor:cluster`(ii) still gives
$\lambda_{\min}\ge1-2^{-1/2}$ from their single overlap; nor does it absorb `thm:disjointrobust` in
*strength*, which keeps the sharp $(1-\delta^2)$. R20 wrote them as **complementary rather than
nested** and said so --- the right call, and it declined to claim a containment "a referee would
check in a minute".

## Route R20 --- first four passes

Final: **wstate 24pp, dicke 45pp**, both 0 errors / 0 warnings / 0 bad boxes / 0 undefined refs,
every numbered statement proved, cited, or computation-attributed. Fourth pass added a new top-level
Dicke $\S5$ "The approximate rank as a capture problem" (`thm:capture`, `prop:cheapbound`,
`rem:orthuseful`, `prop:gersh`, `lem:flatF`, `thm:disjointrobust`, `cor:disjointdicke`, the
$\chi F\in[1.125,1.64]$ table and the sieve-artefact argument), `cor:beta2` (any $\beta>2$ beats the
record; $\beta\le2$ forced at $k=2$), `rem:middle`, and R15's tile material.

**R20 pushed back on one of my corrections, and it is right (Verified).** I asked it to audit every
middle-layer statement after R22's fidelity correction. It kept `cor:magic`(i)
($\chi(\ket T^{\otimes n})=2^{\Omega(n)}\Rightarrow\chi(D^n_{n/2})=2^{\Omega(n)}$) on the ground that
this runs through $S(m)$ and the restriction $\chi(D^m_k)\le\chi(D^{2m}_m)$ and never touches
fidelity. I re-derived the chain: if $\chi(D^{2m}_m)=2^{o(m)}$ then by restriction every layer
$\chi(D^m_k)=2^{o(m)}$, so $S(m)\le\sum_k\chi(D^m_k)=2^{o(m)}$, so
$\chi(\ket T^{\otimes m})\le S(m)=2^{o(m)}$. Correct, and independent of $F$. **R22's correction is
about what Conjecture H *certifies* at the middle layer, which is a different question** --- a
lower-bound conjecture with a weak certificate is uninformative, not false. Keeping the two separate
is the right call.

## Route R20 --- first two passes

Second pass: **wstate 24pp, dicke 37pp**, both 0 errors / 0 warnings / 0 bad boxes / 0 undefined
refs, pure ASCII. R17 imported as W $\S7.6$ with the Lovitz--Steffan comparison stated both ways;
R19's Theorem 1 imported at full strength in both papers ("kill fraction" renamed "loss fraction"),
Prop. 6' as Dicke `prop:deletion`; Dicke $\S6.5$ rewritten as "One barrier, not four" around R19's
$\eta^\ast$ theorem; new $\S6.6$ on the approximate category with the two exponents, $\nu=1\Rightarrow$
loss $=0$, and $\beta=k/2$ versus $\Theta(n)$; $\S6.8$'s corollary restated with the
**polynomially small** hypothesis and the exact-rank conclusion; R21's Theorem B and BCHK Thm 5.3
added to both. Flags worth recording:
- **F-10 (a real gap in R17, correctly repaired).** R17's proof cites `cor:phinonuniform` for
  $q\notin L_{\mathrm{GHZ}}$, but that corollary carried the hypothesis $a\ne0$, which fails for
  $q=(0,b)$ with $\lvert b\rvert$ odd. **Verified harmless:** for $q=(0,b)$ the projector gives
  $P_p=Z^{b_p}$, not all equal since $b\notin\{0^n,1^n\}$, so the device applies; the hypothesis was
  used only in the corollary's last sentence. R20 restated the corollary without it.
- **F-12.** R19 labels its Theorem 4 upper bound *Plausible*; R20 re-derived both probability
  estimates independently and states it as a theorem. Recorded here as Plausible with two
  independent derivations.
- **F-13.** $\alpha=2$ is claimed only for $W_m\otimes W_m$, where R19 proves the cost side; the
  $\alpha=k$ entry for $D^n_k$ rests on round 6's open cost lemma and is *not* claimed. Correct.

## Route R20 --- first pass

Both papers compile clean (wstate 21pp, dicke 31pp; 0 errors, 0 warnings, 0 bad boxes, 0 undefined
refs). C1--C13 and C14--C17 applied; R11 and R14 integrated as Dicke $\S5.5$ and $\S\S6.5$--$6.6$
(including the transfer principle in both directions); three unsourced statements fixed; five
cross-references to the wrong problem number corrected; the W paper's false "tight for $n\le3$"
remark removed. R17, R19 and R21's Theorem B remain to be imported.

## Route R15 --- tiles (`15-tiles.md`), finished: **records, a collapse of two questions into one, and a bug**

- **New $k=3$ record, Proved (residual exactly $0$, three certified terms).** $c^\ast_3\le1/12$: tile
  T3 $=D^7_3$ plus one pendant triple on a fresh eighth vertex, $\lvert E\rvert=36$, $\chi=3$,
  $\mathrm{eff}_3=12$ (was $35/3$). Also $\chi(D^8_4)=3$ exactly.
- **Proposition T1, Plausible.** The hypergraph-tile calculus at every layer:
  $c^\ast_k=\lim\chi(D^n_k)/\binom nk=1/\sup_H\mathrm{eff}_k(H)$ via Keevash designs, so
  $c^\ast_k=0\iff\mathrm{eff}_k$ unbounded. The $k$-general form of R11's Prop. 1.3.
- **Proposition T2, Plausible.** $\mathrm{eff}_{k_1+k_2}\ge\mathrm{eff}_{k_1}\mathrm{eff}_{k_2}$, hence
  $c^\ast_{k_1+k_2}\le c^\ast_{k_1}c^\ast_{k_2}$: $c^\ast_4\le9/256$, $c^\ast_5\le1/64$,
  $c^\ast_6\le27/4096$.
- **Lemma A', Plausible.** A flat inside the layer $W_k$ has dimension $\le k$, the extremal ones
  being exactly the boxes $\prod_{i\le k}\{a_i,b_i\}$. Generalises the "$2\times2$ block" of R5/R7.
- **Theorem E, Plausible: $M_2(2)=10$, attained only by $K_5$, on any number of vertices** --- this
  upgrades round 6's exhaustive-to-9-vertices result to a theorem, via the radical/Witt
  classification of quadratic level sets. **Theorem F: $M_3(2)=20$** ($D^6_3$ optimal).
- **Lemma L / Corollary L1, Plausible, and this is the structural highlight.** Links and deletions do
  not increase $\chi$, so $\chi(D^n_k)\ge\max\{\chi(D^{n-1}_{k-1}),\chi(D^{n-1}_k)\}$; in particular
  $$\chi(D^8_3)\ \ge\ \chi(D^7_2).$$
  **The $k=3$ and $k=2$ questions are one question.**
- **Answer to my $k=3$ test, heuristic but well argued.** $M_2(r)=4,10,16$ (second difference $0$)
  versus $M_3(r)=8,20,36$ (second difference $4$, i.e. $\mathrm{eff}_3=2r+6\to\infty$, which would
  give $c^\ast_3=0$). **$\chi(D^8_3)$ decides which pattern is real.** A certified rank-4 search
  stalls at the identical rational residual $385/118$ from independent restarts --- the programme's
  usual signature of a real obstruction --- so the reading is $\chi(D^8_3)\ge5$, the quadratic
  pattern breaks, and **$c^\ast_3>0$: the $k=3$ layer does NOT kill the cubic transfer.**
- **Exhaustive negatives, Proved for the stated families.** No rank-3 sieve+merge graph tile on
  $V_{\mathrm{even}}(7)$ with junk $\le14$ reaches $\lvert E\rvert\ge17$ (so $16/3$ stands); all
  $2^{22}$ quadratics on $V_{\mathrm{odd}}(7)$ give T3 as the maximum; all $2^{21}$ purely quadratic
  sieves on $V_{\mathrm{odd}}(8)$ give no rank-3 $3$-uniform tile with $\lvert E\rvert\ge37$.

### **BUG, Verified, affecting round-6 numbers (R15 $\S6$)**

`scripts/bip_pursuit.py`'s `greedy_stab` **does not certify its output**, despite its docstring:
`pauli_table` casts to `complex64`, so $\lvert\langle P\rangle\rvert=1$ reads as $1-10^{-5}$, the
loop exhausts its iterations re-projecting one Pauli, and then **returns the non-stabilizer vector
anyway**. It reported an "exact" rank-4 decomposition of $D^8_3$ (residual$^2=9\cdot10^{-28}$) whose
terms have non-constant modulus. `scripts/r15_stabpursuit.py` is a certified replacement.

**Coordinator's damage assessment (Verified by hand and by an independent certified check).** The
$\gamma$ values that reached the papers are **safe**, for reasons independent of the buggy script:
- $\gamma(3,3)=3$: the upper bound is the explicit identity
  $g_2\otimes g_2=\tfrac12\mathbf 1+\tfrac12\tau\otimes\tau-\delta_{(11,11)}$ with $\tau=CZ\ket{++}$.
  I re-checked it in `complex128`: **residual exactly $0$, and all three terms certified stabilizer
  ($\lvert\langle P\rangle\rvert\in\{0,1\}$ to $0.00$ over all $256$ Paulis)**. The lower bound
  $\ge3$ is round 6's T1, an analytic bound.
- $\gamma(3,4)\le4$ and $\gamma(4,4)\le4$ are the pairing bound $\lceil a/2\rceil\lceil b/2\rceil$, not
  a search; their lower bounds came from the lifting-based exhaustive method, not from `bip_pursuit`.
- The $c^\ast\le3/32$ record tile is an exact identity from a different script with a stabilizer check
  on every term.
**Repo-wide audit (coordinator, complete).** The only round-6 file that uses the tool is
`attacks/round6/11-bipartite-tiles.md` $\S4$, and nothing there is endangered:
- Its positive "residual $0$" runs are at $(3,3)\,r{=}3$, $(4,4)\,r{=}4$, $(4,6)\,r{=}6$,
  $(5,5)\,r{=}9$, $(3,4)\,r{=}4$ --- every one of which is either a known identity or exactly the
  pairing bound $\lceil a/2\rceil\lceil b/2\rceil$. They are calibrations, not new upper bounds.
- Its negative runs ($(4,4)\,r{=}3$ best $49/16$; $(3,4)\,r{=}3$ best $21/16$) are **strengthened**,
  not invalidated, by the defect: the buggy search ranges over a *larger* set than the stabilizer
  states, so a nonzero best residual there implies a nonzero residual over the stabilizer states a
  fortiori. (They remain heuristic searches, not exhaustions, as they always were.)
So the defect changes no recorded claim anywhere in the repository. It is logged because the tool
must not be reused, and because `bip_pursuit`'s docstring asserts a certification it does not perform.

## Route R22 --- robust bounds for Dicke (`22-robust-dicke.md`), finished

- **Exact reformulation (Proved).** $\chi_\delta(\psi)=\min\{M:\mathrm{cap}_M(\psi)\ge1-\delta^2\}$,
  both directions with no slack --- Mehraban--Tahmasbi's Lemma 3.4 is one half. **Approximate rank
  *is* the capture problem**, and WLOG every optimal approximant is $P_S\psi$.
- **The cheap bound, settled (Proved).** $\mathrm{cap}_M\le MF$ holds **iff** $S$ is orthonormal.
  Substitutes: $\mathrm{cap}_M\le MF/(1-\theta)$ under a Gershgorin condition --- so "each term
  overlaps at most one other" already gives Conjecture H up to a factor $3.41$, with no flatness
  hypothesis --- and unconditionally $\mathrm{cap}_M\le F\,\Xi(M)$, capped at $\Omega(F^{-0.792})$.
  A stabilizer state *orthogonal to $\psi$* can double the capture, so **any argument of the form
  $\sum_{l\in S}\lvert\langle s_l,\psi\rangle\rvert^2$ is wrong in principle.**
- **Main positive result (Proved).** For every **flat** $\psi=N^{-1/2}\mathbf 1_L$ and every
  approximant with pairwise disjoint supports, $\chi_\delta(\psi)\ge(1-\delta^2)/F(\psi)$ ---
  **Conjecture H, robustly, sharply, at constant $\delta$.** Weakening to $L$-disjoint with
  orthogonal leaks degrades it to $(1-\theta)(1-\delta^2)/F$, so **the only escape is near-total leak
  cancellation.** For Dicke: $\chi_\delta(D^n_k)\ge(1-\delta^2)\binom nk/\rho_k=\Omega_k(n^k)$ under
  that hypothesis, with $\rho_k<\infty$ proved via a new rigidity lemma.
- **Two barriers (Proved).** The symmetric-subspace relaxation is not capped at $n+1$ as I expected;
  it is **vacuous already at $M=1$**, because $\Pi_{\mathrm{Sym}}\delta_x\propto D^n_{\lvert x\rvert}$
  is parallel to the target. The **support** relaxation caps exactly at $\binom nk$ --- the
  conjectured truth --- and isolates the off-support leak as the unique discrete input.
- **Recalibration (Proved), and it lowers the bar.** $\chi_{n^{-C}}(D^n_k)=\Omega(n^\beta)\Rightarrow
  \chi(\ket T^{\otimes m})=\tilde\Omega(m^\beta)$, so **any $\beta>2$ beats the record**: at $k=3$ it
  suffices to prove $\Omega(n^{2.4})$, not $\Omega(n^3)$. Also: the projection--separation lemma has
  $\nu^2=1/2$ at cost $2/n$, i.e. $\beta=\Theta(n)$, so **polynomially small $\delta$ does not rescue
  it either** --- only genuinely one-shot arguments survive.
- **Conjecture H on the Dicke family is NOT refuted, and the anomaly is explained (Proved).**
  $F(D^6_3)=5/8$ and $F(D^7_3)=35/64$ exactly (over all affine subspaces, $n\le8$), so
  $\chi F=1.25$ and $1.64$; **at every exactly known point $\chi F\in[1.125,1.64]$.** The small
  values $\chi(D^6_3)=2$, $\chi(D^7_3)=3$ are the mod-4 sieve artefact: its junk is empty exactly on
  a $k$-independent table of six pairs and a single point on four more, and the continuation is
  *proved* linear. **This answers the question I put to R15 and R22: the small values are not
  evidence against Conjecture H.**
- **Correction to R21 (Verified by the coordinator).** $\lvert\langle+^n,D^n_{n/2}\rangle\rvert^2=\binom
  n{n/2}/2^n=\Theta(n^{-1/2})$, so $F(D^n_{n/2})=\Omega(n^{-1/2})$ and Conjecture H certifies only
  $\Omega(\sqrt n)$ there --- **weaker than the elementary $\lceil(n-k+1)/2\rceil$, so the middle
  layer is the worst place to work, not the best.** R21's $2^{\tilde\Omega(\sqrt m)}$ survives but at
  $k\approx0.147n$, where the fidelity-certified maximum is $2^{0.228n}$ (Plausible, not re-derived).
- **Numerics.** $19$ new $\mathrm{cap}_M$ values ($n\le12$, $k\le3$, $M\le4$, free search over all
  stabilizer states): **no violation of $\mathrm{cap}_M\le MF$**, and **equality for $W_n$ whenever
  $3M\le n$**, so the conjecture is sharp. Overlap beats the disjoint optimum by $0.2\%$ once, never
  approaching $MF$.
### R22 addendum --- P2 largely proved, and a general overlapping-terms bound

- **Theorem 10.1 (coverage bound), Verified --- one line, fully general.** For any unit $\psi$ and
  any family $S$ with supports $A_l$, $U=\bigcup_lA_l$: $\lVert P_S\psi\rVert^2\le\lVert\Pi_U\psi\rVert^2$.
  *Proof:* every $w\in\mathrm{span}(S)$ vanishes off $U$, so $\langle\psi,w\rangle=\langle\Pi_U\psi,w\rangle$,
  and $\lVert P_S\psi\rVert=\max_{w\in\mathrm{span}S,\lVert w\rVert=1}\lvert\langle\psi,w\rangle\rvert$. $\square$
- **Corollary 10.2, Verified, and it is the first bound in the programme that constrains
  *overlapping* terms.** For flat $\psi=N^{-1/2}\mathbf 1_L$, if every term meets $L$ in at most $b$
  points then $\lvert U\cap L\rvert\le Mb$, so $\lVert\Pi_U\psi\rVert^2\le Mb/N$ and
  $$\chi_\delta(\psi)\ \ge\ \frac{N(1-\delta^2)}{b}\qquad\text{--- no disjointness, no incoherence, \emph{constant} }\delta.$$
  It subsumes the "all terms are basis vectors" branch of the paper's `lem:sep` ($b=1$) and beats
  Conjecture C's constant for $b\le2$. **Caveat the paper must state:** $b$ is not automatically
  bounded --- the even-weight subspace contains all of $W_2$ --- so the corollary buys a robust
  $\Omega(n^2)$ for $D^n_2$ only together with a bound on $b$, and round 6's weight-one rigidity
  (a flat containing $b$ of the $e_i$ has dimension $\ge b-1$, hence support $\ge2^{b-1}$) is the
  natural partner: large $b$ forces a large leak. **Coverage $+$ leak is now the shape of the
  remaining argument.**
- **Theorem 10.4, Plausible: P2 proved in the extremal class**, unconditionally and *with overlaps
  allowed*. The fidelity-extremal states for $W_n$ are exactly $s_I^\pm=\tfrac12(\delta_{e_{i_1}}+\delta_{e_{i_2}}+\delta_{e_{i_3}}\pm\delta_{p_I})$,
  $\lvert I\rvert=3$; distinct ones meet only on $E_n$ and always with value $+\tfrac12$, so the signs
  drop out, $G=\tfrac14(I+H)$ with $H_{ll'}=\lvert I_l\cap I_{l'}\rvert$, and two Cauchy--Schwarz steps
  give $\lVert P_V\mathbf 1_{E_n}\rVert^2\le\tfrac94M$ with equality iff the $I_l$ are pairwise
  disjoint --- **which is exactly where the threshold $3M\le n$ comes from.** Proposition 10.6
  generalises, and shows round 6's Theorem 4.3 is the *disjoint specialisation of a single
  inequality*.
- **Refutation attempt failed.** Simulated annealing over $M$-tuples of arbitrary stabilizer states,
  $10$ restarts $\times\,3\cdot10^4$ moves, three seeding regimes, at seven $(n,M)$ including
  $3M=n$: ratio $\mathrm{cap}_M/(MF)=1.000000$ in **all seven**, never above.
- **The $D^n_2$ obstruction, localised (Plausible).** Corollary 10.2 transfers verbatim; Theorem 10.4
  does not, because the $D^n_2$-extremal states are the even-weight subcubes on $6$ coordinates
  ($\rho_2=225/32$), and for even $k$ every such subcube contains $0$ --- so $A_I\cap A_J\supseteq\{0\}$
  always and the *private leak point* driving Theorem 10.4 does not exist. That is now a finite
  combinatorial question about even-weight subcubes.
### R22 addendum II --- a robust $\Omega(n^2)$ for $D^n_2$, and Conjecture C refuted

- **Lemma 13.1 (the interpolation), Plausible.** With $w=P_V\mathbf 1_L$, $P=\lVert w\rVert^2$,
  $\sigma_l=\lvert\langle\mathbf 1_L,s_l\rangle\rvert$, $m_l$ the modulus of $s_l$ on its support and
  $\pi_l$ the number of off-$L$ points of $A_l$ owned by no other term,
  $$P\le\Big(\tfrac1{\lvert U\cap L\rvert}+\tfrac1\Sigma\Big)^{-1},\qquad\Sigma=\sum_l\sigma_l^2/(\pi_lm_l^2).$$
  Coverage bounds the on-$L$ part, privacy the off-$L$ part; adding gives the interpolation I asked
  for. For $W_n$ it returns $M\rho_1(b)\le\tfrac94M$ **for every $b$ at once** --- small $b$ killed by
  coverage, large $b$ by leak --- balancing exactly at $b=3$, and re-proving Theorem 10.4 in three
  lines.
- **Theorem 14.2, Plausible and a milestone.** $\chi_\delta(D^n_2)\ge\tfrac{16}{225}\binom n2(1-\delta^2)=\Omega(n^2)$
  **at constant $\delta$**, against all decompositions into fidelity-extremal states, **overlaps
  allowed** --- elementary, explicit, no Haar measure and no synthesis theorem. The extremal states
  are classified (Lemma 14.1): $s_I^c=2^{-5/2}(-1)^{Q_c}$ on the even-weight subcube of a $6$-set,
  and the weight-$6$ point $\mathbf 1_{I_l}$ is always private, so $\pi\ge1$.

#### **Conjecture C is REFUTED --- verified independently by the coordinator**

Two extremal states on **disjoint** $6$-sets with opposite sign at the origin meet only at $0$ and
have overlap $g=-\tfrac1{32}$; a *negative* overlap **increases** capture, and for $M=2$,
$\mathrm{cap}_2=2v^2/(1+g)=\tfrac{32}{31}\cdot2F>2F$. I rebuilt both states from the classification at
$n=12$ and measured $g=-0.03125000$, $\mathrm{cap}_2=14.516129032$ against $2F=14.062500000$, ratio
$1.032258065=32/31$ to nine digits.

**The mechanism is an odd/even-$k$ dichotomy, not an accident, and it explains the numerics.** The
extremal support is the parity subcube $A_I$, and $0\in A_I$ **iff $k$ is even**. For $k$ odd ($W_n$
included) disjoint index sets give genuinely disjoint supports, $G=I$, and $\mathrm{cap}_M=MF$
exactly --- **which is why every $W_n$ search in this round returned ratio $1.000000$ and no
refutation was found.** For $k$ even the terms always share the origin and its sign is a free bit.
- **Corrected Conjecture C$'$: $\mathrm{cap}_M\le C\,MF$ for an absolute constant $C$.** Nothing
  asymptotic changes --- $C=O(1)$ is all the transfer principle consumes --- and R22's own Thm 4.3$'$
  predicts $C\le17/16$, comfortably containing the true $32/31$. **R22's P2 for $W_n$ is unaffected**
  ($k=1$ is odd); it is the general-$k$ conjecture that fails.
- **Residue, named exactly (Open Lemma L22.2).** Lemma 13.1 needs $\pi_l\ge1$: every term must own one
  off-$L$ point. The only families violating this are **sieve-type**, where several terms share one
  affine support. What kills sieves asymptotically is that their junk grows like $2^m$; converting
  that into a bound for a *mixture* of sieve and simplex terms needs a third inequality.

- **Superseded by the above:** mixed $b_l\ge3$ with non-private, cancelling leaks. Completing it gives
  $\chi_\delta(W_n)\ge\tfrac49n(1-\delta^2)$ at constant $\delta$.
- **Superseded:** P2, $\mathrm{cap}_M(W_n)=MF$ for
  $3M\le n$, which would give a **constant-$\delta$ robust linear bound for $W_n$** --- beating
  Lovitz--Steffan's robust $\sqrt n/\log n$.

## Route R23 --- amplitude accounting (`23-amplitude-accounting.md`), finished: **L19.1 is a genuine escape**

- **Theorem 1, Verified by the coordinator (re-derived by hand and checked numerically over $20\,000$
  random instances, where it is tight to $10^{-4}$).** For *any* decomposition $\psi=\sum_{l\le r}c_ls_l$
  into linearly independent unit stabilizer states with Gram matrix $G$,
  $$r\ \ge\ \lambda_{\min}(G)\,\xi(\psi)\ \ge\ \lambda_{\min}(G)/F(\psi).$$
  *Proof:* $1=\lVert\psi\rVert^2=c^\ast Gc\ge\lambda_{\min}\lVert c\rVert_2^2$; $\sqrt\xi\le\lVert c\rVert_1\le\sqrt r\lVert c\rVert_2$. $\square$
  **No map, no induction, no configuration --- it is one-shot, so it holds at constant $\delta$**
  ($\chi_\delta\ge\lambda_{\min}((1-\delta)/(1+\delta))^2/F$), which is exactly what R19's Cor. R4.1
  proves impossible for every Efficiency-Principle mechanism. It feeds R21's transfer directly.
- **Why it escapes every barrier of the round (Plausible, and the argument is convincing).** R7's
  Lemma 1.1 needs scale invariance and the extent is degree-1 homogeneous --- indeed $\xi$ is the
  *maximal* subadditive degree-1 accounting, so every L19.1-shaped scheme is dominated by it.
  R19's barriers are statements about mechanism *families* and are silent here. And **both of R19's
  adversaries are nearly orthonormal, i.e. exactly where Theorem 1 is sharp**: random configurations
  have $\mathbb E\theta\le\sqrt2\,r2^{-n/2}$, and **R19's Proposition 8 adversary --- its sharpest
  negative calibration, the $\pm$-pairing basis of the radius-2 ball --- is an orthonormal basis**,
  $\lambda_{\min}=1$. Spreading a decomposition defeats counting and is precisely what makes
  amplitude accounting sharp. Lemma 8 makes this a dichotomy: two stabilizer states with overlap
  $2^{-j/2}$ are merged by an explicit cost-$j$ contraction, so $\lambda_{\min}<\lambda$ forces a pair
  mergeable at cost $\le2\log_2(r/(1-\lambda))$. **Either the decomposition is well conditioned and
  Theorem 1 bites, or it has a near-parallel pair and R19's merging bites.**
- **The ceiling is the conjecture itself (Thm 3), and no other method in the programme is.** The
  method outputs at most $\xi$, and $\xi(W_n)\in[\tfrac49n,\tfrac n2]$ against $\chi=\lceil n/2\rceil$;
  $\xi(D^n_k)=\Theta_k(\binom nk)$, which is Conjecture H; $\xi(\ket T^{\otimes n})=2^{0.2285n}$, which
  is Bravyi--Gosset. Compare the other ceilings: $\Theta(n)$ (R19), $n+1$ (R18), $m^2$ (R21). Even
  the *universal* form, capped by $\Xi(r)\ge r^{1.263}$, has ceiling $\chi\ge\xi^{0.792}$, i.e.
  $n^{2.38}$ for $D^n_3$ --- **super-quadratic, one-shot, at constant $\delta$.**
- **Unconditional new bound (Cor. 7.1, Plausible).** $\chi_\delta(D^n_k)\ge\kappa c_k^{-1}((1-\delta)/(1+\delta))^2\binom nk$
  at constant $\delta$, for **every** layer $k$, over all decompositions that are pairwise orthogonal
  or whose overlap graph has components of size $\le2$ ($\kappa=1-2^{-1/2}$, unconditional because
  distinct stabilizer rays overlap $\le2^{-1/2}$). Strictly generalises the W paper, which had this
  only at $k=1$ and only for disjoint supports.
- **Lead 3 answered negatively, with proof (Prop. 14).** No bias/moment invariant can work: stabilizer
  states are an exact 3-design, but $\lvert X_n\rvert=2^{n^2/2+O(n)}$ against dimension $2^n$, so
  Markov on $\mathbb E_s\lvert\langle s,\psi\rangle\rvert^{2t}$ is vacuous for all $t\le n/2$. **The
  analytic-rank analogy fails at cardinality, not at design order**, and the surviving translation of
  "bias" is the dual norm, i.e. the extent. A clean negative worth recording.
- **What remains (Problem R23.1).** Everything reduces to *conditioning*: show every decomposition of
  $D^n_k$ of length $\le\epsilon\binom nk$ has $\lambda_{\min}\ge\lambda$. A **universal** bound is
  Refuted ($\Lambda^\ast=0$), so it must be target-specific. Consistency corollary: **if $c^\ast=0$
  then optimal decompositions of $D^n_2$ are asymptotically singular.**

### **$\beta=\Theta(n)$ for Pauli codes is FALSE, not merely unproved (R19's repair, third iteration)**

R19 has now repaired its own Theorem R5, and the error was worse than the counterexample showed:
**restrictions to affine subspaces *are* stabilizer-code projections** ($M\le L_Z$), with
$\nu^2=(1-\epsilon)^k$ --- so old R5(i) and old R5(ii) contradicted each other outright. The claim
"$\beta=\Theta(n)$ for Pauli-code projections" is **withdrawn as false**. R20's remark carrying the
$n=400$ Pauli-code measurements must go too: R19 reports that the `nu_pauli` column plotted the
false bound and verified nothing, and has removed it. **The $\ket+$-contraction column is genuine**
(a direct norm computation, not a Pauli-expectation argument): $\beta_+=69$ at $n=200$, $138$ at
$n=400$, i.e. $\Theta(n)$.

**Theorem R5$'$ (the correct statement, Plausible).** For $\psi=D^n_k$, $k$ fixed, any isotropic $M$
with $\dim M=t$, $d_Z=\dim(M\cap L_Z)$, $s=t-d_Z$:
$$\nu^2=2^{-t}\sum_{q\in M}\varepsilon(q)\widehat\psi(q)\ \le\ 2^{\,d_Z-t}+\frac{c_k}{n},\qquad c_k\to2k,$$
bounding the $X$-type Pauli expectations by $\lvert S_k\cap(S_k+a)\rvert/\binom nk\le c_k/n$ instead
of falsely asserting they vanish --- and $X_1X_2$ on $W_2$ is the $\lvert a\rvert=2$ case and the
maximiser. **Corollary R5$'$.1:** $s\ge\log_2n\Rightarrow\beta=\Theta(\log n)$; conversely
$\beta=O(1)$ forces $s=O(1)$, so **up to $O(1)$ generators a robust mechanism must be a Clifford
image of an affine restriction.** The operational instruction survives and is sharper: the dichotomy
is $\beta=\Theta(\log n)$ versus $\beta=O(1)$, with the $O(1)$ side *exactly* the restrictions.

### **R19 $\times$ R23: the alternation does NOT close (Theorem 12.3, Plausible), and it damages R23**

- **Ledger (Prop. 12.1).** One Lemma-8 merge has $\eta=1/r$ at cost $j\approx2\log_2r$, so
  $\eta>\epsilon\iff r=O(n/\log n)$, and iterating merges alone gives $\chi=\Theta(n/\log n)$ ---
  *below* the existing $n/2$.
- **The adversary, and it is the damaging part.** The **path basis** of the radius-2 ball:
  $v_i=\tfrac1{\sqrt2}(\delta_{x_i}+\delta_{x_{i+1}})$, unit stabilizer states forming a basis of
  $\mathcal V_n$, hence by R19's own Prop. 7 an **optimal** decomposition of a generic $\psi\in\mathcal V_n$
  with $\chi=d=\Theta(n^2)$ known exactly. Measured $\lambda_{\min}(G)=\Theta(d^{-2})$
  ($\lambda_{\min}d^2=1.234$ to four digits at $d=22,37,56,79$), and $\xi\le\chi=d$, so **R23's
  Theorem 1 returns $\le1.234/d=o(1)$: vacuous on the programme's most rigid known-quadratic
  target.** Merging does not rescue it either ($\eta=O(\epsilon^4)$, measured $\eta/\epsilon<1$ at
  every $t\le6$).
- **Why the dichotomy fails.** $\lambda_{\min}$ small can be a *collective* near-degeneracy of $d$
  terms with every individual overlap small; Lemma 8 then correctly returns *one* cheap merge, but
  there are $\Theta(d)$ pairs to remove and only $n$ qubits. Closing the alternation needs a
  *fraction*, which is exactly the $\eta>\epsilon$ statement R19 forbids. **The join does not evade
  the barrier, it re-encounters it one level down.** Also (Prop. 12.2) the alternation is not robust:
  Lemma 8's Clifford is chosen from the terms, so by R5$'$ the merge step generically has
  $\nu^2=O(1/n)$ and amplification $n^{\Omega(K)}$ --- **R23's one-shot robustness is not inherited by
  any inductive use of it.**
- **Coordinator's reading.** This is a genuine blow: Problem R23.1 is **false** for the generic
  radius-2 ball state, at optimal length. What survives is precisely what R19 says --- Theorem 1 used
  *non-inductively*, with a conditioning bound specific to $W_n$ or $D^n_k$. **Target-specificity is
  now forced, not stylistic**, and the burden on R23/R27 is to show $D^n_2$ differs from the generic
  ball state, which is not obvious: both have $\Theta(n^2)$ rank on the same support.

### R22 addendum III --- sieve clusters are harmless, and **two routes converge on one quantity**

- **Lemma 16.1 (Proved).** On a fixed support $A\cong\F_2^d$: every stabilizer state on $A$ lies in the
  span of **two real** ones (via $i^\alpha=\tfrac{1+i}2+\tfrac{1-i}2(-1)^\alpha$); for fixed $Q$ the
  $\{e_{Q,\ell}\}_\ell$ are an **orthonormal basis**; and across distinct quadratic classes
  $\lvert\langle e_{Q,\ell},e_{Q',\ell'}\rangle\rvert=2^{-r}\le\tfrac12$ by Dickson --- strictly better
  than the universal $2^{-1/2}$.
- **Corollaries 16.2/16.3 (Proved): the sieve obstruction is removed.** A one-class cluster is
  orthonormal ($P_j\le M_j\rho$ exactly); a sieve cluster is two singleton classes, $\lambda_{\min}\ge\tfrac12$,
  so $P_j\le2M_j\rho$. Calibration against the known optimal small cases lands the right way:
  $W_4$ ($P=4\le4.5$), $D^6_2$ ($P=\tfrac{225}{16}=M\rho$ **exactly**), $D^5_2$, $D^6_3$. **Open Lemma
  L22.2 is discharged.**
- **Exact value of the refuting family (Proved, Sherman--Morrison).**
  $\mathrm{cap}_M/(MF)=\tfrac{32}{31}\big(1-(\sum_l\epsilon_l)^2/(M(31+M))\big)$ --- exactly $32/31$ for
  every even $M$ with $6M\le n$.
- **Conditional theorem now quotable.** If the $M$-subsets arising in a $\delta$-approximant of
  $D^n_2$ have $\lambda_{\min}\ge\mu$ then
  $\chi_\delta(D^n_2)\ge\mu(1-\delta^2)\tfrac{32}{225}\binom n2=\Omega_\mu(n^2)$ at constant $\delta$.

> **CONVERGENCE (coordinator).** R22's residue --- $\lambda_{\min}$ of a Gram of stabilizer states with
> *distinct supports*, which it notes is not bounded below ($\mu(r)\approx2^{-1.3r}$) --- **is exactly
> R23's $\Lambda^+$ question, reached independently from the capture side.** And R23's straightening
> applies to R22's problem **for free**: $\mathrm{cap}_M=\max_{\lvert S\rvert=M}\lVert P_S\psi\rVert^2$
> depends only on $\mathrm{span}(S)$, so one may always replace $S$ by the best-conditioned stabilizer
> basis of that span. That converts R22's exponential $2^{-1.3r}$ into R23's polynomial
> $\Lambda^+(r)\approx r^{-1.26}$. **Caveat, and it is the reason this does not finish $D^n_2$:**
> R23's criterion $\beta<k/2-1$ is unsatisfiable at $k=2$, and R22's hoped-for $\mu=\Omega(1)$ is
> excluded universally by $\Lambda^+(r)\le r^{-0.263}$. So the unconditional $\Omega(n^2)$ for $D^n_2$
> needs the $M$-subsets arising *for that target* to avoid the bad spans --- target-specificity again,
> now from two directions at once. **Note also that $\Lambda^+(r)\le r^{-0.263}$ rests on R9's
> $\Xi(r)\ge r^{1.263}$, which round 6's R12 left as a Sketch; that input should be checked before the
> exclusion is relied on.**

### R22 addendum IV --- the Sketch is a theorem, and a robust super-quadratic bound under the weakest hypothesis yet

- **Straightening propagated (Prop. 17.1, Proved).** $\mathrm{cap}_M$ is a function of $\mathrm{span}(S)$
  alone, so one may pick the best-conditioned stabilizer basis *before* bounding, and every such basis
  has $\lVert v\rVert^2\le MF$: hence $\mathrm{cap}_M\le MF/\Lambda^+(M)$. **Corollary 17.2 shows
  R23's $\beta<k/2-1$ criterion and R22's own $F^{-0.792}$ ceiling are literally the same statement**,
  because $\Xi(r)\le r/\Lambda^+(r)$ --- both give $n^{2.376}$ at $k=3$ and nothing at $k=2$. Two sides
  of one obstruction.
- **The Sketch I flagged is a theorem (Verified by R22, and the check is the right one).**
  $\Xi(r)\ge(r/2)^{1.263}$ is **Proved**, so round 6's Cor. 13.2 must be relabelled: (i) $F(\psi_\ast)=5/12$
  verified exhaustively by enumerating every $3$-qubit stabilizer state as $2^{-d/2}i^{\alpha+2Q}\mathbf 1_A$
  over every affine $A\subseteq\F_2^3$ --- the enumeration returns **exactly $1080$**, the true count
  $2^3\prod_{k\le3}(2^k+1)$, so it is complete and non-redundant; (ii) only the *lower* bound
  $\xi\ge1/F$ is needed, so round 6's polygon LP is **not** load-bearing; (iii) multiplicativity for
  $\le3$-qubit factors is BBCCGH **Proposition 1**, quoted verbatim, and $\psi_\ast$ is a $3$-qubit
  state. **So $\Lambda^+(r)\le2^{0.263}r^{-0.263}$ stands and a universal $\mu=\Omega(1)$ is false;
  R22 withdraws its own "if R27 supplies $\mu=\Omega(1)$".**
- **Proposition 19.1 / Corollary 19.3 (Proved) --- the round's weakest-hypothesis robust bound.**
  Combining $\lvert A\cap L_k\rvert\le\sqrt{\rho_k}\,2^{\dim A/2}$ with coverage,
  $$\chi_\delta(D^n_k)\ \ge\ \frac{(1-\delta^2)\binom nk}{\sqrt{\rho_k}\,2^{\bar d/2}},\qquad\bar d=\max_ld_l.$$
  Hence: **any $\delta$-approximant whose terms all have affine dimension $O(1)$ has rank
  $\Omega_k(n^k)$ at constant $\delta$** --- no disjointness, no incoherence, no extremality, no
  privacy. This covers *every* decomposition in the programme's tables ($b=3$ simplices, $\le6$-set
  parity subcubes, sieve pairs are all $O(1)$-dimensional), and **at $k=3$ it would give the cubic
  magic-state bound.**
- **Corollary 19.2 (Proved), the shape of any counterexample.** A rank-$n^{2-\eta}$ approximant of
  $D^n_2$ **must** contain terms of affine dimension $\ge2\eta\log_2n-O(1)$, each putting a
  $1-O(n^{-\eta})$ fraction of its mass *off* the weight-two shell, with those leaks cancelling to
  within $\delta^2$ --- and by Lemma 16.1 the cancellation cannot be within a cluster, so it is forced
  cross-cluster between $\Omega(\log n)$-dimensional supports. **R22 explicitly declines to dress
  "no known decomposition does this" up as a proof**, which is the right call.

### **A methodological warning (R22, and it generalises)**

R22 found a bug of its own: **a local search whose dictionary lacks the right quadratic phases
systematically *under-reports* $\mathrm{cap}_M$.** Before the second extremal phase of Lemma 14.1 was
added, the annealed search returned $\mathrm{cap}_2(D^{12}_2)=0.2066$ --- *below* $2F=0.2131$ --- and
could not find the refuting family at $0.2199$. With the corrected dictionary it reproduces
$0.2199413490=\tfrac{32}{31}\cdot2F$ exactly. **Every search-based "no violation" claim in the round
must be read with this caveat**; a search that fails to find a violation may simply have an incomplete
dictionary. R22's proved statements do not depend on any search.

### **R23's recovery: STRAIGHTENING defeats the path basis, and reformulates Bravyi--Gosset**

R23 reproduced R19's adversary exactly ($\lambda_{\min}d^2\to\pi^2/8$; and annealing shows its own
targets are no better --- $\min\lambda_{\min}$ over length-$r$ decompositions of $W_4$ runs
$0.646,0.191,0.120,0.051$), accepted the refutation in full, **and then repaired the method.**

- **Theorem 19 (straightening), Verified as non-circular by the coordinator.** All optimal
  decompositions have the *same* length $\chi$, and if $\mathcal S$ is one then $\psi\in\mathrm{span}(\mathcal S)$,
  so **any other stabilizer basis of that same span is another decomposition of the same length**.
  Hence one may take the best-conditioned one. With
  $\Lambda^+(r)=\inf_V\max_{\mathcal S}\lambda_{\min}(G_{\mathcal S})$ over $r$-dimensional
  stabilizer-spanned $V$,
  $$\chi_\delta(\psi)\ \ge\ \Lambda^+\big(\chi_\delta(\psi)\big)\Big(\tfrac{1-\delta}{1+\delta}\Big)^2\xi(\psi).$$
  Non-circular: $\Lambda^+$ is quantified over all such $V$ and applied to the unknown optimal one.
- **It returns the exact truth on R19's own adversary (Verified).** The path basis spans the
  *coordinate* subspace $\mathcal V_n$, whose point masses $\delta_x$ are an orthonormal stabilizer
  basis of the same span (the change of basis is triangular), so $\lambda_{\min}=1$ and Theorem 19
  gives $\chi\ge\xi=\Theta(n^2)$ **precisely where Theorem 1 was vacuous.**
- **Straightening changes the rate from exponential to polynomial (the key number).** Measured
  $\Lambda^+(r)\le0.500,0.317,0.175$ against the unstraightened $\mu(r)\le0.293,0.134,0.0399$ ---
  ratios $1.71,2.37,4.38$, i.e. $\Lambda^+(r)\approx r^{-1.26}$ rather than $2^{-1.3r}$. Caveat
  recorded by the route: small search, $n\le3$, $r\le4$.
- **The criterion, and it is a live target.** With $\Lambda^+(r)\ge\Lambda_0r^{-\beta}$ one gets
  $\chi_\delta(D^n_k)=\Omega_{k,\delta}(n^{k/(1+\beta)})$ at constant $\delta$, hence
  $\chi_\delta(\ket T^{\otimes m})=\tilde\Omega((m/k)^{k/(1+\beta)})$, and **the record is beaten iff
  $\beta<k/2-1$**: $\beta<1/2$ at $k=3$, $<1$ at $k=4$, $<3/2$ at $k=5$, $<2$ at $k=6$. **The measured
  $\beta\approx1.26$ would break the record at layer 5.** Constant conditioning is not needed; a
  condition number $O(r)$ already suffices at layer 4.
- **Problem R23.1$'$ replaces R23.1: is $\Lambda^+(r)\ge r^{-O(1)}$?** Prop. 20 gives
  $\Xi(r)\le r/\Lambda^+(r)$, so $\Lambda^+(r)\le r^{-0.263}$ --- not constant --- and **any polynomial
  lower bound on $\Lambda^+$ implies Bravyi--Gosset** (via $\xi(\ket T^{\otimes n})=2^{0.2285n}$).
  So this is again a mechanism exactly as strong as the theorem it would prove --- the fourth such in
  the programme --- **but it is the first clean reformulation of the conjecture as a purely
  linear-algebraic question about the stabilizer variety, with no reference to magic states.**
- **My Q1 answered negatively, with proof (Prop. 21).** The path device does *not* give a short
  decomposition of $D^n_2$: by R22's coverage bound a chain of terms of support $\le S$ needs
  $r\ge N(1-\delta^2)/S$, so at $S=2$, $r\ge\binom n2/2$ --- **the device is long for exactly the same
  reason it is ill-conditioned.** Residual danger: a short chain of *large* terms.
- **My Q2 refined, not refuted (Theorem 16).** The right invariant is not coverage but **multiplicity**:
  $\theta_l\le2^{-d_l/2}\sum_{x\in A_l}\hat m(x)-1$, which for uniform support dimension is exactly
  (average multiplicity on $A_l$) $-1$, with threshold $2$. **The path basis has average multiplicity
  exactly $2.000$ at $n=6,8,10,12$ --- sitting precisely on the threshold**, the same calibrating role
  R19's Prop. 8 plays on the counting side. Corollary 16.1: average multiplicity $\le2-\eta$ gives
  $\chi_\delta(D^n_k)\ge\eta\kappa_\delta\binom nk/c_k$ at every layer, strictly containing R22's
  disjoint class.
- **Priority recorded by the route itself (good practice):** R22 $\S2$ independently had the $1/F$ half
  of Theorem 1, R23's Theorem 6, and the $F^{-0.792}$ ceiling. **Priority is R22's.**

### R23 $\S11$ --- the theory of $\Lambda^+$, and a target with no magic state in it

- **Theorem 26 (Proved).** Two unit stabilizer states at the *universal maximum* overlap $2^{-1/2}$
  always span a $2$-space containing an **orthogonal** stabilizer pair. Two cases: $A\subsetneq A'$ with
  $d'=d+1$ (equality forces $q'-q$ constant on $A$, so the residual is $s'$ restricted to the coset,
  which is affine, flat and quadratic-phased); and $A=A'$, where **Dickson** gives modulus $\le\tfrac12$
  for constant $a$ and $\le\sqrt2\,2^{-\rho}$ otherwise, so equality forces $\rho=0$ and the span
  splits along a hyperplane. **This is R22's Lemma 16.1 machinery applied to the cross-support case ---
  the two routes now share a proof, not just a quantity.**
- **Theorem 27 / Corollary 27.1 (Proved): the first exact value.** The straightening move multiplies
  $\det G$ by $(1-2^{-1})^{-1}=2$ and $\det G\le1$ by Hadamard, so the greedy terminates in
  $\le\log_2(1/\det G)$ moves; hence every stabilizer-spanned subspace has a stabilizer basis with all
  overlaps $\le\tfrac12$, and $\Lambda^+(2)=1/2$ against $\mu(2)=0.293$. Verified exhaustively at
  $n=2,3,4$ ($1043$ top-overlap pairs, **all** straighten). **Corollary 27.2** reduces the whole
  question to volume: $\Lambda^+(r)\ge\Delta^+(r)/e$, so **the object to analyse is maximisation of
  $\det G$ over stabilizer bases**, and Theorem 26 is its first move.
- **Why $\Lambda^+\gg\mu$, structurally (Theorem 30).** A single-quadratic-class cluster is, after a
  diagonal Clifford, Clifford-equivalent to $\{\ket0,\ket+\}^{\otimes d}$ --- **the universal
  $\mu$-extremiser** --- whose full span is a *coordinate* subspace, where $\Lambda^+=1$. So the
  configuration that makes $\mu$ exponentially small is destroyed by straightening, exactly as it was
  for R19's path basis. **Extremisers for $\Lambda^+$ must therefore be *stabilizer-poor* spans**
  (no orthogonal stabilizer basis, all overlaps $\le\tfrac12$, overlap graph of minimum degree $\ge2$),
  which matches the measurement (3 and 5 stabilizer states at $r=3,4$).
- **Problem R23.2, the sharp form:** does the span of a short decomposition of $D^n_k$ contain
  $\dim V$ pairwise-orthogonal stabilizer states? A coordinate span suffices; the only danger is a
  stabilizer-poor $V$, and such a $V$ has few, *large* supports --- which pay leak, so R22's coverage
  bound is the natural source of the contradiction.
- **The layer calculus, worked out (item 4).** The $k$-dependence of the transfer sits only in
  constants, so the exponent $k/(1+\beta)$ is untouched. At the measured $\beta=1.26$: $k=3\to n^{1.33}$
  (dead), $k=4\to n^{1.77}$ (dead), $k=5\to n^{2.21}$ (**live**), $k=6\to n^{2.65}$ (**live, with
  room**). **The chain/path rate is exactly $\beta=2$, so layer 6 needs no more than:**
  > *no stabilizer-spanned subspace is worse conditioned than a path.*

  A statement with no magic state, no target and no mechanism in it; **false for $\mu$, not known to be
  false for $\Lambda^+$**, and Theorem 26/27 is its first case. Caveats recorded by the route: the
  constants are $2^{-O(k)}$, so the bound says nothing below $n\approx8k$, and since tilings give
  $c^\ast_k\le2^{-1.24k}$ the method stays below the known upper bound and can never be tight at large
  $k$. **Recommendation: layer 5 is the right target, layer 6 the safe one.**
- R23's searches use complete enumeration (`all_stab`, counts verified $1080/36720/2423520$), not a
  dictionary, so R22's under-reporting trap does not apply to them.

### R23 $\S12$ --- conditioning bounded below, and **layers $\le4$ are excluded**

- **Theorem 31 (Verified by the coordinator, by hand and numerically).** Write
  $s_l=2^{-d_l/2}i^{q_l}\mathbf 1_{A_l}$. Then $G=DMD$ with $D=\mathrm{diag}(2^{-d_l/2})$ and
  $M_{ll'}=\sum_{x\in A_l\cap A_{l'}}\overline{i^{q_l}}i^{q_{l'}}\in\Z[i]$. $M$ is Hermitian positive
  definite with Gaussian-integer entries, so $\det M$ is a **positive rational integer**, hence $\ge1$:
  $$\det G\ \ge\ 2^{-\sum_ld_l},\qquad \lambda_{\min}(G)\ \ge\ e^{-1}2^{-\sum_ld_l}.$$
  (The second step is AM--GM against $\mathrm{tr}\,G=r$.) I checked $\det M\ge1$ over $4000$ random
  flat-stabilizer families --- minimum observed exactly $3$ --- and the $\lambda_{\min}$ bound holds with
  margin. **This answers round 6 $\S11$, which recorded that no exponential lower bound for $\mu$ was
  known**, explains *why* $\mu$ is exponential (support dimensions add), and identifies $\sum_ld_l$ as
  the right potential: every straightening move strictly decreases it, superseding Theorem 27's
  determinant argument for termination.
- **Both known ill-conditioning mechanisms die under straightening.** The $\mu$-extremal tensor family
  spans a coordinate subspace ($\Lambda^+=1$); and **Proposition 32: chains straighten to stars** ---
  the path hyperplane also carries the star basis $u_i=\tfrac1{\sqrt2}(\delta_{x_0}+\sigma_i\delta_{x_i})$
  with $G=\tfrac12(J+I)$ and $\lambda_{\min}=\tfrac12$, so the chain rate $r^{-2}$ is straightened away.
  **That is the structural case for $\Lambda^+=\Omega(r^{-2})$.**
- **Theorem 33 (rigidity and tensorisation), Plausible.** Call $V$ *rigid* if it has exactly $\dim V$
  stabilizer rays, no two orthogonal. Via the flat stabilizer Schmidt decomposition
  (Fattal--Cubitt--Yamamoto--Bravyi--Chuang), rigid subspaces **tensorise exactly**:
  $\Lambda^+(V_1\otimes V_2)=\Lambda^+(V_1)\Lambda^+(V_2)$.
  - **Cor. 33.1 excludes a universal $\Lambda^+=\Omega(1)$ by a self-contained three-qubit
    computation** --- $V_\ast=\mathrm{span}(\ket{000},\ket{{+}{+}{+}})$ is rigid with
    $\Lambda^+=1-2^{-3/2}$, giving $\beta\ge0.6294$ --- **with no $\Xi$, no LP and no multiplicativity.
    So the exclusion no longer depends on the chain I asked R26 to check.**
  - **Cor. 33.2: $\beta\ge\log_3(1/0.3169873)=1.0458$**, from the extremal rigid $r=3$ span.
- **Consequence, and it is a proved negative that narrows the programme.** The record is beaten iff
  $\beta<k/2-1$, so with $\beta\ge1.0458$:

  | layer $k$ | needs $\beta<$ | status |
  |---|---|---|
  | $2,3$ | $0,\ 0.5$ | **excluded** |
  | $4$ | $1$ | **excluded** (margin $5\%$) |
  | $5$ | $1.5$ | open --- needs $\Lambda^+=\Omega(r^{-3/2})$ |
  | $6$ | $2$ | open --- exactly the "no worse than a path" target |

  **Amplitude accounting can never give $\omega(m^2)$ through a Dicke layer $k\le4$.** At
  $\beta=1.0458$ layers 5 and 6 would give $n^{2.44}$ and $n^{2.93}$.
- **Refutation search found none:** $\Lambda^+\cdot r^2=2.000,2.853,2.795$ at $r=2,3,4$ --- never below
  $2$. A truncation guard is logged (truncation can only *under*-report $\Lambda^+$, the direction that
  would fake a refutation), and **a bug in the orthogonality test was caught and fixed before any
  conclusion was drawn** --- exactly the discipline this round has been asking for.
- **Convergence again:** $\sum_ld_l$ is simultaneously R23's straightening potential and the quantity
  R22's Prop. 19.1 bounds from below, so **on $D^n_k$ straightening provably cannot be run to
  completion** --- the residue is the rigid case, which is where R22 $\S19$ also lands.
- Corrections made: my constant $2^{0.263}$ was wrong ($2^{1.263}=2.40$), and two statements that had
  used the sharper $\Xi(r)\ge r^{1.263}$ are fixed.

### R23 $\S12.5$--$\S12.7$ --- monotonicity proved, and **the target is a classical theorem**

- **Theorem 35 (monotonicity of $\Lambda^+$), Verified by the coordinator.** $\Lambda^+(r+1)\le\Lambda^+(r)$.
  Pad $V\mapsto\tilde V=V\otimes\ket0$ (harmless), then take
  $V'=(\tilde V\otimes\ket0)\oplus\C(\ket+^{\otimes(n+1)}\otimes\ket1)$. If a stabilizer state
  $s=u\otimes\ket0+\gamma\ket{+^{n+1}}\otimes\ket1$ had $u\ne0\ne\gamma$, the last coordinate would be a
  non-constant affine functional on the affine support of $s$, hence balanced, forcing
  $\lvert\mathrm{supp}(u)\rvert=2^{n+1}$ --- impossible, since $u$ is supported in $\F_2^n\times\{0\}$.
  So the stabilizer states of $V'$ are exactly the two blocks, the Gram is $\mathrm{diag}(G,1)$, and
  $\Lambda^+(V')=\Lambda^+(V)$. **This repairs Prop. 20 (no more "for infinitely many $r$") and upgrades
  Cor. 33.2 to all $r$: $\Lambda^+(r)\le3^{1.0458}r^{-1.0458}$.**
- **The $\xi$ versus $1/F$ correction costs nothing, as R26 predicted.** R23 checked the downstream use:
  the layer table and the criterion $\beta<k/2-1$ are **unaffected**, because $\S10.2$ already runs
  through $\xi(D^n_k)\ge1/F(D^n_k)=\binom nk/c_k$ --- the same $c_k=2^{\Theta(k)}$ appears either way, so
  not even the constant moves. Both of R26's one-line repairs applied as supplied.
- **No improvement to $\beta$, and the target survives every configuration in reach.** Four further
  sweeps under an exact-or-skip policy (never truncate, since truncation is the only way to manufacture
  a false refutation): at $r=5$ on $n=3$, $r=3$ and $r=4$ on $n=4$. **Across all six sweeps
  $\Lambda^+(V)\,r^2\in[2.00,4.00]$ --- never below $2$**, and the data is consistent with the stronger
  $\Lambda^+(r)\ge2r^{-2}$. So $\beta\ge1.0458$ stands, layers $\le4$ stay excluded, layers 5 and 6 stay
  live.

> **The identification (Sketch, and it is the most illuminating thing in the round).** After
> straightening all overlaps are $\le\tfrac12$, so in the leading case (overlaps in $\{0,\pm\tfrac12\}$)
> $G=I+\tfrac12A$ with $A$ a signed adjacency matrix, and $G\succ0\iff\lambda_{\min}(A)>-2$.
> **The target $\Lambda^+(r)=\Omega(r^{-2})$ is exactly the classical $\lambda_{\min}\ge-2$ gap.** By
> Cameron--Goethals--Seidel--Shult (root-lattice representation; the $E_8$ exceptions have $\le36$
> vertices) together with $A+2I=B^\top B$, **the extremal configuration is the path and the rate is
> $\Theta(r^{-2})$** --- which is why $r^{-2}$ is the right exponent and why Prop. 32 (chains straighten
> to stars) is the natural repair. Caveats stated by the route: the general case needs the complex-gain
> analogue of CGSS on the lattice $2^{-n/2}\Z[i]$ that Theorem 31 already uses, and integrality alone
> gives only Theorem 31's exponential bound ($\det(A+2I)\ge1$ *is* Theorem 31 in the graph case) --- the
> $r^{-2}$ rate comes from the **classification**, not the arithmetic. **So the remaining problem is a
> known-shaped theorem rather than a miracle.**

### R23 $\S13$ --- **the real case is proved**, and the true extremisers are one scale down

- **The literature, with a sharp boundary (Verified by R23, saved to
  `literature/sources/txt/lambda-min-minus-two.txt`).**

  | gains | status |
  |---|---|
  | $\{0,\pm1\}$ real | **classified** --- Cameron--Goethals--Seidel--Shult 1976; Vijayakumar 1987 ($\lambda_{\min}\ge-2\iff$ representable in $D_N$ or $E_8$); Chawathe--Vijayakumar 1990 |
  | $\mu_4$ / $\Z[i]$ | **classified** --- Greaves, arXiv:1102.1555, *J. Algebra* 372 (2012) |
  | $\mu_8$ / $\Z[\zeta_8]$ | **not classified** --- only the easy direction; Taylor/Greaves cover imaginary *quadratic* rings, and $\Q(\zeta_8)$ is quartic |

- **The alphabet, proved exactly (Prop. 37).** $\langle s,s'\rangle=2^{-(d+d')/2}M$ with $M\in\Z[i]$,
  and Gaussian integers of norm $2^k$ are exactly $u(1+i)^k$, so
  $\langle s,s'\rangle\in2^{-j/2}\mu_8$, lying in $\mu_4$ exactly when $d+d'-j$ is even. After
  straightening $G=I+E$ is a **mixed-scale $\mu_8$-gain matrix**, and switching is free, so only cycle
  gains matter.
- **Theorem 36 (the real case), Proved with an explicit constant.** If all overlaps lie in
  $\{0,\pm\tfrac12\}$ then $\lambda_{\min}(G)\ge\min(c_0,1-\cos\tfrac{\pi}{r+1})\ge2/(r+1)^2$: via
  $G\succ0\iff\lambda_{\min}(A)>-2$, Vijayakumar's $D_N$-or-$E_8$ representation ($E_8$ forcing
  $r\le8$), $A+2I=B^\top B$ with $B$ the signed incidence matrix, positive definiteness forcing every
  component to be a tree or an unbalanced unicyclic graph, then Fiedler's
  $\lambda_2(L)\ge2(1-\cos\tfrac\pi N)$ with the path as the equality case.
  **So $\beta\le2$ in the real top-scale class --- exactly what layer 6 needs.**
- **And then R23 corrected its own $\S12.7$, which is the valuable part.** Printing the Grams of the
  $\Lambda^+$-extremal spans shows they are **not** in Theorem 36's class: at $r=3,4$ *every*
  off-diagonal modulus is $2^{-3/2}$, not $\tfrac12$, with genuine $\mu_8\setminus\mu_4$ gains. The
  $r=3$ value is exact and closed-form --- the $3$-cycle with gain $e^{3i\pi/4}$ has
  $\lambda^3-3\lambda-2\cos\phi=0$ at $\cos\phi=-2^{-1/2}$, giving $\lambda_{\min}=-2\cos\tfrac\pi{12}$ and
  $$\Lambda^+(3)\ \le\ 1-\tfrac1{\sqrt2}\cos\tfrac\pi{12}=0.3169872981\ldots$$
  **I verified this independently: the cubic root is exact to machine precision, the closed form
  matches the machine value to ten digits, and $\beta\ge\log_3(1/0.3169873)=1.0458$.** Consistency
  check that convinces me the picture is right: the *real* path at $r=3$ would give
  $0.2929<0.3170$, and it is unattainable precisely because its span straightens to a star.
- **Consequence: $\S12.7$ was right in form, wrong in scale.** The classical $-2$ problem is the
  sub-case "all overlaps $\tfrac12$"; at scale $2^{-3/2}$ the threshold is $-2^{3/2}$, and **Greaves
  does not transfer** --- the integral matrix has diagonal $2^d$ and off-diagonal Gaussian integers of
  norm $2$, i.e. the condition is $\lambda_{\min}(N)>-4$, not the spectrum-in-$[-2,2]$ normalisation,
  and no integral rescaling connects them.
- **Problem R23.5 (the precise missing mathematics).** Hermitian matrices over $\Z[\zeta_8]$ with
  $\lambda_{\min}\ge-2^{3/2}$. Real top-scale is Theorem 36; $\mu_4$ top-scale should follow from
  Greaves; **$\mu_8$ at scale $2^{-3/2}$ is where the extremisers actually live, and it is not in the
  literature.**
- $\S13.5$ keeps the two apart, as instructed: integrality alone gives only Theorem 31's exponential
  bound ($\det(A+2I)\ge1$ *is* Theorem 31 in the graph case); the $r^{-2}$ rate comes entirely from
  the classification plus Fiedler.

### **CORRECTION --- both clauses of `thm:beta` were wrong (R23 found (ii), R20 found (i))**

**(i), found by R20 in its own write-up and not previously flagged by anyone.** The claim that
$\rho_S$ is diagonal "because distinct $u$ give orthogonal conditional states" is false: the
conditional vector depends on $u$ only through $\lvert u\rvert$, so $\rho_S$ is **block-constant with
rank-one blocks** on the weight classes, with eigenvalues $\binom tj\binom{n-t}{k-j}/\binom nk$ whose
maximum is $\Theta(1)$ and is in general *not* the $j=0$ term. So "$\nu^2\le(1-\epsilon)^k$ for every
contraction", hence "$\beta\ge k/2$", was unproved. **What survives, and is now all the paper claims:**
the restriction $\bra{0^t}$ *achieves* $\beta=k/2$, and the deletion $\bra{+^t}$ has $\beta=\Theta(n)$
(re-derived independently). Pauli codes are now a computation-attributed remark carrying the $n=400$
measurements and the false proof displayed, and the paper says openly that we do not know whether
some other stabilizer contraction beats $\beta=k/2$ --- the eigenvector needed is a Dicke state on
$S$, not a stabilizer state.

**(ii), found by R23, verified by the coordinator.**

R19 claims the only Paulis with $\langle D^n_k,W_qD^n_k\rangle\ne0$ are $I$ and $Z^{\otimes n}$.
**False:** $X_1X_2$ fixes $W_2=\ket{01}+\ket{10}$, so $\langle W_2,X_1X_2W_2\rangle=2$. I confirmed
this directly. Machine counts: $32$ of $40$ nonzero Paulis have $a\ne0$ at $(n,k)=(4,2)$, $240/272$ at
$(5,2)$, $512/544$ at $(6,3)$. **The conclusion $\beta=\Theta(n)$ may survive, but its proof does
not, and `thm:beta` is already in the Dicke paper.**

## Route R24 --- proof systems above degree two (`24-sos.md`), finished

- **Theorem 1, Verified, and strictly stronger than R18's Local Rank Barrier --- one line, no
  subadditivity, no rank.** If $\Xi$ is *any* $\prod_jGL(V^{(j)})$-invariant function with
  $\chi\ge\Xi$ --- any degree, any proof system --- then $\Xi(\psi)\le\min_g\chi(g\psi)$. And
  $\ket T^{\otimes n}$ and $\ket{0^n}$ lie in **one local-$GL$ orbit** (take $g_j:\ket0\mapsto\ket0+\omega\ket1$),
  so $\Xi(\ket T^{\otimes n})\le\chi(\ket{0^n})=1$: **no local invariant of any kind can separate a
  magic state from a basis state.** R18's theorem is the special case $\Xi=\mathrm{rank}\,A/\rho$.
- **Proposition 2, Plausible: SoS escapes the barrier**, because $X_n$ is not $G$-stable --- the
  moment matrix of the *relaxation* involves $I(X_n)$ and is not $G$-covariant. **Explicit witness:**
  R18's sextic $F_{x,y}$ with $\lvert x\rvert\not\equiv\lvert y\rvert$ has
  $F_{x,y}(\ket T^{\otimes n})=\pm2\omega^{\lvert x\rvert+\lvert y\rvert}\ne0$ --- a degree-6
  certificate of $\chi(\ket T^{\otimes n})\ge2$ at every $n$, which Theorem 1 forbids to any
  invariant. So the two theorems together delimit the frontier exactly.
- **Theorem 3 (a new equation), Plausible.** $F_{x,y}$ is blind to $W_n$ and $D^n_k$ (0/1 vectors).
  The first equation of $X_n$ that sees the $\mathbb F_2$-affine support is
  $$G_{x,y,z}(\psi)=\psi_x\psi_y\psi_z\big(\psi_x^4-\psi_{x+y+z}^4\big)\in I(X_n)_7,$$
  since $x,y,z\in A$ forces $x+y+z\in A$ in characteristic 2. It certifies $\chi\ge2$ for $W_n$,
  $D^n_2$, $D^n_3$ at every $n$, with explicit witness triples.
- **Theorem A (proof-complexity barrier), Plausible --- the route's main result.** For a *pencil
  family* $s_1,\dots,s_m$ (any $m$ basis states are one), if $\psi\in\mathrm{span}(s_i)$ has
  $\chi(\psi)=m$ then every $F$ vanishing on $\Sigma_{m-1}(X_n)$ with $F(\psi)\ne0$ has
  $\deg F\ge\tfrac14(5^m-1)$: the $\tfrac14(5^m-1)$ vectors $c\in\{0,\pm1,\pm i\}^m$ mod $i^{\mathbb Z}$
  give distinct hyperplanes whose product divides $F$. Consequences: $\rho=\Omega(5^m/m)$ for any
  flattening, so **R18's Question R18.1 is impossible in the tight regime**; and
  $\tfrac14(5^m-1)=6,31,156$ **explains R18's measured explosion $6,>24,1500$**. It also resolves
  R18's monotonicity caveat: $\beta_r$ is the wrong quantity, and localising it at the target removes
  the monotonicity in $n$.
- **Honest limitation, stated plainly by the route.** The bound is exponential only when the
  certificate is *tight*; the programme wants a constant-factor-loose $\Omega(n^2)$ for $D^n_2$, where
  the device degenerates. Measurements suggest the degeneration is an artefact (Conjecture 6); if the
  loose regime is also super-polynomial the algebraic route closes outright. **That is the one live
  question left on the algebraic side.**
- **The brief's calibration target is four orders of magnitude out of reach, and the sizes decide it
  without a solver.** The correct stabilizer equation is the degree-8 Rényi-2 purity identity
  $\sum_{a,b}\lvert\langle s\vert X^aZ^b\vert s\rangle\rvert^4=2^n\lVert s\rVert^8$ --- exactly where
  R18 predicted the entrance --- so the moment matrix is $\binom{M+4}4$: $91\,390$ at $(n,r)=(3,2)$.
  My suggested cheap relaxation ("equal modulus or zero") is **Refuted**: it gives
  $\chi_Y(W_n)=\chi_Y(D^n_k)=1$.
- **Correction to R18 (Verified as a reading error):** R18's table $\dim I(X_n)_6\ge1,\ge24,\ge672$ has
  the inequality backwards --- a mod-$p$ rank is a lower bound, so the kernel dimension is an *upper*
  bound.

## Route R26 --- adversarial verification (`26-verification.md`), first sweep

**16 items checked. 13 Confirmed, 1 Confirmed-with-repair, 1 Gap, plus four smaller corrections.**
Confirmed clean: R9's $\Xi(r)$; R15's Lemma L / Cor. L1 (**the load-bearing one --- no gap**), the
three tile identities (*exactly* zero in Gaussian-rational arithmetic, every term certified stabilizer
by an independently written test), Prop. T1, Prop. T2 and the $c^\ast_4\le9/256$ chain, Lemma A';
R19's `thm:desc`/`cor:desc`/`thm:etastar`, Thm R5$'$ and Cor. R5$'$.1, Prop. 6$'$, Thm 12.3; R23's
Cor. 7.1; R24's Theorem A; R22's Lemma 10.3, Thm 10.4, Cor. 10.2, Prop. 19.1 and Cor. 19.3.

### **A false lemma inside two theorems of the Dicke paper (Verified by the coordinator)**

`writeup/dicke/main.tex` l. 871: *"Since $E$ lives on at most $d+1$ vertices, $\lvert E\rvert\le\binom{d+1}k$."*
**False.** I checked R26's counterexamples by computing $\F_2$ hull dimensions directly: the
$4$-cycle has $k=2$, $d=2$, $\lvert E\rvert=4>3$; the box $W_2^{\otimes3}\subseteq W_3$ has $d=3$,
$\lvert E\rvert=8>4$. Correct form: a connected graph on $v$ vertices has hull dimension $v-2$
(bipartite) or $v-1$, so $v\le d+c+1$.
- **`prop:rank2` ($M_2(2)=10$) survives with two repairs, both supplied by R26**: the corrected vertex
  bound in the $\rho=0$ case, and the **missing non-common-support case**, which the theorem claims
  ("on any number of vertices") but the original proof never treated.
- **`thm:rank2k3` ($M_3(2)=20$) is a GAP.** With the lemma withdrawn nothing excludes $h\ge4$. The
  *conclusion* is verified for $v\le9$ by exhaustion ($105\,411$ flats at $v=8$, $820\,931$ at $v=9$),
  attained by $D^6_3$. **It must be restated with that hypothesis.**

### Smaller corrections from R26

- **Constant fix.** $\Lambda^+(r)\le r/\Xi(r)\le2^{1.263}r^{-0.263}=2.4\,r^{-0.263}$, **not**
  $2^{0.263}$ as I wrote above and relayed to R22, R23 and R20. Mine, and now corrected.
- **R24's Theorem A "explains" the measured explosion is too strong** (my wording). It matches
  $\beta_1=6$ exactly and *sharpens* $24<\beta_2\le101$ to $\ge31$, but is a factor $9.6$ short of
  $\beta_3=1500$. R24's own file already says the bound is not tight; my summary overstated it.
- Dicke l. 804: "altering one entry by a bounded amount changes this only by a constant factor" is
  wrong (Weyl gives an additive $0.41$, useless against $\Theta(d^{-2})$); the conclusion holds by a
  different route R26 supplies (the least eigenvector has $u_{d-1},u_d=O(1/d)$, so the rank-2
  perturbation contributes $O(d^{-3})$).
- Prop. T1 cites Keevash where only the Rödl nibble is needed.
- **Consistency test on R22's Cor. 19.3 (worth recording):** at $\delta=0$ the bound must not exceed
  R15's constructions, and gives $0.0667$ against T1's $3/16$ and $0.0236$ against T3's $1/12$ ---
  factors $2.8$ and $3.5$ of room, tight enough that a wrong constant would have shown. Also: **$\ket0$-padding
  a tile does not raise its terms' affine dimension, so tiled decompositions have $\bar d\le6$--$7$
  uniformly in $n$** --- the reason $\bar d=O(1)$ really does cover the programme's tables.
- **Not yet checked, and now the most load-bearing gap in the verification:** R23's **Theorem 19
  (straightening)**, R16's $S(10)$ certificates, and R22's Lemma 16.1 Gauss-sum step. R22's $\S7$/$\S11$
  annealing tables are **unverified and should be treated as such**, since that failure mode
  manufactures "no violation".

## Route R28 --- the barriers paper (`writeup/barriers/main.tex`), **30pp, final**

Ending settled, and it is sharper than anything I had proposed: the rate comes **not** from the alphabet
(R30's Kronecker result), **and not from realisability alone** --- a genuine stabilizer quadruple has
$r^2\lambda_{\min}=0.545$, a quintuple $0.437$ --- but from **$\det$-maximality, the passage from a basis
to the best basis of its span.** The bad quadruples are bad bases of good subspaces; the worst $r=3$ span
at $n=3$ carries fifteen rays and has $\Lambda^+(V)=1$. R28's own observation, which I think is right:
that is exactly the step that fixed its $\Lambda^+$ definition and licenses its Corollary 8.6, so **the
same constraint arrived from the metric side and the definitional side independently.**

**Theorem 8.8's gap is discharged, and the resolution is better than the fix I asked for.** R28 had
isolated the missing step as "the least eigenvalue of the Gram of an arbitrary system of $2r$ independent
roots is bounded below by its value on a simple system" --- which it could not prove. R30's $\S6.1$ makes
it **unnecessary**: after realifying and splitting into root-lattice components (every root lies in one
component; independence forces exactly $n_i$ per component), one needs only a *per-type* bound --- $\det\ge1$
plus AM--GM for $E_{6,7,8}$, Fiedler for $A_n$ after independence forces a tree, Fiedler plus the
unbalanced-cycle lemma for $D_n$. **Isolating the step converted a vague "routine apart from something"
into a sentence that turned out to be both checkable and avoidable.**

R24's barrier is now $\S4$'s closing subsection and the two sections rhyme explicitly, with the $D^5_2$
witness cross-referenced three ways (the internal model's degree-$\le9$ false certificate, the $2D^5_2$
identity in $\S7$, and the quadratic-level-set line making $\chi(D^5_2)\le2$ true) --- one thread rather
than three examples.

## Route R28 --- earlier passes

**21pp, compiles clean from scratch** (0 errors, 0 warnings, 0 bad boxes, 0 undefined refs, pure
ASCII), with `NOTES.md` as an audit map and a $\S1.4$ "Provenance" classifying every numbered
statement as proved here / quoted from a companion / quoted with the proof only in the source.
Structure: four sections, one per ceiling --- mechanisms ($\Theta(n)$), equations (the tensor rank),
reductions ($m^2$), moments (nothing) --- then $\S7$ "What was tried and broke" (seven items) and
$\S8$ on the open door.

- **Only two statements are quoted without proof, both flagged at the point of use** --- R19's
  $\eta^\ast$ upper half and R24's Theorem A --- and **neither is used to prove anything else**, so an
  adverse verification verdict would touch only two subsections. **Both have since been Confirmed by
  R26**, so R28 may upgrade them.
- **It cites the companions by *name*, not number**, because the Dicke paper's numbering shifted twice
  while it was writing. Correct engineering judgement; the conversion is a mechanical final pass.
- **NEW FINDING (Prop. 7.1): R28 refutes the Dicke paper's own open problem `prob:flatH` for even
  $k$.** It reconstructs the two extremal states explicitly on disjoint $6$-sets and proves
  $g=-1/32$, $v=15\cdot2^{-5/2}$ and the ratio $32/31$ **by hand**, matching R22's numerics to nine
  digits. So the paper currently poses as open a question that is false as stated. **The Dicke paper
  must be updated.**
- **Second pass: it turned its own weakest link into a theorem (Lemma 8.2, Plausible but exhaustively
  checked).** Its Prop. 7.1 had depended on R22's classification of the $D^n_2$ fidelity maximisers,
  exhaustive only for $n\le8$ --- and "restrict to $n\le8$" was not available, since the counterexample
  needs two $6$-sets meeting in $\le1$ point, hence $n\ge11$. So it **proved the classification
  instead**: for every $n\ge6$, $\max_s\lvert\langle s,D^n_2\rangle\rvert^2=225/32$, the maximisers
  being exactly the even-weight subcubes of $6$-sets with phase constant on their fifteen weight-$2$
  points. The proof runs through the graph $H$ of weight-$2$ points of an affine $A$: the difference
  space has $\dim W=t$ or $t-1$ according as $H$ is non-bipartite or bipartite (index $1$ iff the cycle
  space contains an odd-cardinality element), giving $b\le\binom{d+1}2$ and $b\le\lfloor(d+2)^2/4\rfloor$
  in the two branches, peaking at $225/32$ ($d=5$, $E=K_6$). Verified over **every** affine subspace of
  $\F_2^n$ for $n\le7$; per-dimension maxima $1,2,4,4.5,6.25,7.03125,6.8906$ as predicted, and it
  reproduces the Dicke table's $F(D^5_2)=5/8$ and $F(D^6_2)=15/32$. **This upgrades the Dicke paper's
  $\rho_2=225/32$ from an $n\le8$ exhaustion to a theorem for all $n$**, and makes Prop. 7.1
  unconditional.
- **Its recommendation on `prob:flatH`, which I am adopting:** retract as stated and replace with *two*
  successors --- (i) the quantitative $\mathrm{cap}_M\le C\,MF$ for an absolute $C$, which is all the
  transfer principle needs and where $C\ge32/31$ is known against R22's predicted $C\le17/16$; and
  (ii) the sharp $\mathrm{cap}_M\le MF$ restricted to **odd** $k$. Restating for odd $k$ alone would
  lose the statement the rest of the programme actually uses.
- It also verified it had **not** inherited the false line-871 lemma (`grep` for `M_3`, `M_2(2)`,
  `tile` returns nothing) and recorded that in NOTES.md so a later editor does not import one.
- **Its own list of what it would not defend to a referee is the best such list produced this round**,
  and two items are substantive: Theorem 4.11 is exponential only in the *tight* regime, which is not
  the regime the programme wants, so $\S4$'s punchline is weaker than it sounds; and the claim that
  the four barriers are "independent --- no two are instances of a common statement" is a judgement,
  not a theorem.

## R26 third sweep --- R29 and R30's Theorem A confirmed; **Theorem C has no proof**

| item | verdict |
|---|---|
| R29 Thm 4 ($I(\Sigma_r)_d=0$ for $d\le2r$) | **Confirmed**, both flagged steps sound |
| R29 $\S1.2$ (refutation of $\Sigma_r\cap L=\Sigma^{\mathrm{int}}_r$) | **Confirmed** |
| R30 Thm A ($G_3$, Kronecker, $\beta_{\mathcal A}\ge3.0759$) | **Confirmed** on every clause |
| R30 Thm C (top-scale $\Omega(r^{-2})$) | **NOT CHECKABLE --- no proof in the file** |
| R23 Thm 35, Prop 39, Thm 33/Cor 33.1 | **Confirmed** |
| R27 table | **Passes calibration**, with one caveat |

- **R29's count is exact, not off by one:** $\sum_{j\in K}(\alpha_j-1)=d-k$ forces at least $2k-d$
  coordinates with $\alpha_j=1$, and $2k-d\ge2p$ *is* $d\le2r$, with equality iff $d=2r$. **And the
  character step is not even load-bearing** --- at $\beta_{a_u}=2$ the fibre is already a single
  monomial, so the mod-4 reduction is never asked to separate $\alpha'=1$ from $5$, the only way a
  coset could bite. Independently certified over $\F_{65537}$ with complete dictionaries: full column
  rank $10/10$, $35/35$, $36/36$, $330/330$, and full rank mod $p$ forces full rank over $\Q(i)$.
- **R30's Theorem A confirmed structurally as well as numerically**, including that $G_3$ is genuinely
  in the admissible class, genuinely positive definite (spectrum $0.0341,1.2588,1.7071$), and that
  Kronecker powers keep all scales $\ge2$ and phases eighth roots. R26 also notes R30 *itself* scoped
  the result correctly, so the "relaxation used as the real thing" trap was avoided by its own author.
- **R27 passes the diagnostic** --- its $r=2$ entry is $0.500000$, agreeing to six digits with R26's own
  exhaustion over all $710$ two-dimensional spans, and $r=3$ is exhaustive over all $561\,235$ spans at
  $n=3$. **Caveat for both papers:** since $\Lambda^+=\inf_V\max_{\mathcal S}$, a heuristic *outer*
  search bounds it above while a heuristic *inner* maximisation pushes it **down**, so at $r=4,5,6$
  (both loops annealed, the last single-seed) the entries are **not one-sided**, and
  "$\Lambda^+(r)r^2$ is increasing" is a statement about the search. **Papers must mark which entries
  are exhaustive ($r=2,3$) and which annealed.**
- Consistency across routes, worth recording: R30's $G_3$ has $\lambda_{\min}=0.0341\ll0.3170=\Lambda^+(3)$,
  **and the gap is exactly the parity rule** --- the two results are compatible and their ratio
  measures what realisability buys.

## R26 second sweep --- straightening verified, with one real correction

| item | verdict |
|---|---|
| R23 Thm 19, exact case + non-circularity | **Confirmed** |
| R23 Thm 19, the $\xi$ factor at $\delta>0$ | **GAP** |
| R23 Cor. 19.1 (path basis repaired) | **Confirmed** |
| R23 Prop. 20 | **Confirmed, corrected statement** |
| R23 Thm 26 | **Confirmed, one lossy step** |
| R23 Thm 27 / $\Lambda^+(2)=\tfrac12$ | **Confirmed** (exhaustive) |
| R22 Lemma 16.1 Dickson step | **Confirmed** (both files) |
| R22 Cor. 16.2 "exactly" | **GAP** (off by one) |
| R16 $S(10)\le24$ and $\le27$ | **Confirmed** |

- **Straightening is sound, and my worry was misplaced.** The proof never needs "optimal
  $\delta$-approximants all have the same length": it takes $\phi$ with $\chi(\phi)=\chi_\delta(\psi)$
  *by definition*, then applies the **exact** statement to $\phi$. Non-circularity is clean.
- **But the robust form must use $1/F$, not $\xi$ (GAP).** Theorem 2's dual witness $y=\psi/\sqrt F$
  has controlled $2$-norm; the optimal witness for $\xi$ has only $\lVert y\rVert_2\le2^{n/2}$, so the
  perturbation term is vacuous at constant $\delta$. **Corrected:**
  $$\chi(\psi)\ge\Lambda^+(\chi)\,\xi(\psi)\ \ (\delta=0),\qquad
    \chi_\delta(\psi)\ge\Lambda^+(\chi_\delta)\Big(\tfrac{1-\delta}{1+\delta}\Big)^2\frac1{F(\psi)}\ \ (\delta>0).$$
  **Damage is near-zero:** $\xi$ and $1/F$ agree up to a constant on the Dicke family and *exactly* on
  $\ket T^{\otimes n}$ ($\xi=1/F=2^{0.2284n}$). The only target where they separate is the generic
  radius-2 ball state --- which is Cor. 19.1's target, but that is an **exact-rank** statement, where
  the $\xi$ form is proved. **So the path-basis repair survives intact.**
- **Prop. 20 holds only along $r_t=\chi(\psi_\ast^{\otimes t})$**, because $\Lambda^+$ is not known to
  be monotone (extending $V$ by an orthogonal stabilizer state need not preserve the *best*
  conditioning). Enough to refute a constant lower bound; it should read "for infinitely many $r$", or
  monotonicity must be proved.
- **Theorem 26 case (b): conclusion right, displayed step insufficient**, with a one-line fix supplied
  ($S_0,S_m$ are real and $\tfrac{1\pm i}2$ orthogonal, so $\lvert\langle s,s'\rangle\rvert\le2^{-\rho}$,
  forcing $\rho=0$). **$\Lambda^+(2)=\tfrac12$ confirmed exhaustively** over all $710$ two-dimensional
  stabilizer-spanned subspaces of the complete $60$-ray dictionary.
- **The Dickson step is correct in both R22 and R23** --- the half-rank reading is explicit and right,
  re-derived via $\F_2^d=\mathrm{rad}\oplus W$. **So neither route breaks**, which was the risk I
  flagged when I asked for them to be checked together.
- **New GAP in R22 Cor. 16.2.** "A single quadratic class is orthonormal, so $P_j\le M_j\rho$ exactly"
  is wrong --- the real *generators* are orthonormal, the cluster's actual states are not (at $d=1$,
  $(1,1)/\sqrt2$ and $(1,i)/\sqrt2$ are same-class with overlap $2^{-1/2}$). Correct: $P_j\le(M_j+1)\rho$,
  and $\le2M_j\rho$ in general. **Cor. 16.3 is unaffected** and the $D^6_2$ calibration stands; the
  word "exactly" must go.
- **$S(10)\le24$ Confirmed independently**, with R26's own structural stabilizer certificate rather
  than R16's: $24$ terms, $0$ non-stabilizer, rank $24$, all eleven Dicke layers fitted to relative
  residual $2.2\cdot10^{-14}$, control $0.99$. **Hence $c_{\mathrm{sym}}\le\tfrac1{10}\log_224=0.4584963$.**
  My worry about "layers versus the whole symmetric subspace" dissolves: the eleven layers are
  independent, rank $11=m+1=\dim\mathrm{Sym}_{10}$, so the two conditions coincide.
- **Enumeration completeness now documented** for every dictionary used, including an undercount bug
  R26 caught and fixed in its own $M_3(2)$ sweep (a global dedup key instead of a per-subspace one).

## Route R29 --- the loose regime (`29-loose-regime.md`), finished: **the algebraic route is NOT closed**

- **Main theorem (Proved, unconditional).** For every $n$, every $r\ge1$ and every $d\le2r$,
  $I(\Sigma_r(X_n))_d=0$; hence $\mathrm{cdeg}_r(\psi)\ge2r+1$ for **every** $\psi$ with $\chi(\psi)>r$,
  and $\beta_r(n)\ge2r+1$ **at every $n$**. This doubles R24's Prop. 5 and is **the first bound growing
  in $r$ that is uniform in $n$**, which R18 $\S8.4$ listed as open. The proof is the polynomial method
  at its exact limit: induct on the support size $k$, substitute $v_{b_u}=\mu_uv_{a_u}$ with
  $\mu_u\in\mu_4$ on $k-r$ disjoint pairs, and note $2k-d\ge2(k-r)$ **is** the hypothesis $d\le2r$;
  characters of $(\Z/4)^{k-r}$ isolate the monomial. Only $e_x\in X_n$ and $e_x+i^te_y\in X_n$ are
  used --- no Sidon hypothesis, no restriction.
- **Matching construction, so R24's device gives exactly $2r+1$ --- linear, not exponential.** For a
  pencil span of dimension $m$ and any $r<m/2$, $\mathrm{cdeg}^{\mathrm{int}}_r(\psi;L)=2r+1$ exactly,
  with $I(\Sigma^{\mathrm{int}}_r)_{2r+1}$ spanned by the squarefree monomials.
- **R24's numerical evidence for its Conjecture 6 is void.** Every entry of its table is
  $\min(2r+1,\text{tight value})$; the apparent jumps occur exactly where $m=2r$ and the monomial stops
  existing. Growth at fixed *slack* is fully consistent with an $O(r)$ law at fixed slack *ratio*.
- **A false modelling assumption in R24, Refuted with computed witnesses.** `r24_loose.py` asserts
  $\Sigma_r(X_n)\cap L=\Sigma^{\mathrm{int}}_r(L)$ --- **false**, because the summands need not lie in
  $L$ ($\ket+^{\otimes n}-((-1)^{q(x)})_x=2\cdot\mathbf 1_{\{q=1\}}$ has $\chi\le2$ with support
  $\approx2^{n-1}$). Exhaustive enumeration at $n=5$ found violations, and **the witness is $2D^5_2$
  itself** --- a correct rediscovery of $\chi(D^n_2)\le2$ for $n\le5$ --- and also for a **Sidon** span,
  which refutes R29's own Conjecture R29.2. R24's *measurements* and its Theorem A survive.
- **SoS retired on principle rather than on size (new, and cleaner than R24's size argument).** Since
  $\Sigma_r$ is a union of *linear* spaces and is closed,
  $\mathrm{cdeg}_r(\psi)>d\iff\psi^{\odot d}\in\mathrm{span}\{v^{\odot d}:\chi(v)\le r\}$: the linear
  relaxation is **exact at every degree**, so no Positivstellensatz certificate can beat a linear
  functional on $\mathrm{Sym}^dV$.
- **Consequences, and they reopen a route I had recorded as closing.**
  - **R24's proof-complexity barrier is exponential only at slack $O(1)$; at constant slack *ratio* it
    is linear**, so its verdict "closed if Conjecture 6 holds" does not trigger.
  - **R18's Question R18.1 is not obstructed in the loose regime**: a flattening certifying $\chi>r$ at
    constant slack ratio needs only $\rho\ge2$, not $\Omega(5^r/r)$. (R18's Local Rank Barrier and
    R24's orbit barrier still stand --- what is gone is the *additional* degree obstruction.)
  - For the Dicke paper: $\chi(D^n_k)\le2$ for $n\le k+3$ is exactly the quadratic-phase-level-set
    phenomenon, in one line.
- **Honest status of Conjecture 6: not refuted, but its mechanism is computed and gives exactly
  $2r+1$, and its evidence is gone.** A super-linear bound could now come only from the *non-internal*
  part of $\Sigma_r\cap L$ --- i.e. from exhibiting new short decompositions of vectors in the span of
  the target's support, which is precisely what the lower bound is trying to exclude. **That closed
  loop is the precise account of what blocks both answers.** Localised counting puts the ceiling at
  polynomial for pencil spans and quasi-polynomial for $L=V_k$ --- never exponential.
- Every $I_d=0$ entry is certified by full column rank mod $65537$ (a rigorous *lower* bound on
  $\mathrm{cdeg}$); deficiencies are recorded only as upper bounds on $\dim I_d$. One R24-style
  undersampling artefact was caught and corrected by a $25\times$ re-run.

## Route R30 --- $\Z[\zeta_8]$ (`30-zeta8.md`), partial: **the matrix problem is refuted; realisability is everything**

*(Cut off by the session rate limit at 20:40; everything below was autosaved.)*

- **Theorem A (Proved): Problem R23.5 as posed is REFUTED.** The $3$-cycle at the **top** scale with
  $\mu_8$ gain, $G_3=I+\tfrac12A(C_3,e^{3i\pi/4})$, is admissible and positive definite with
  $\lambda_{\min}=1-\cos\tfrac\pi{12}$, and **the admissible class is closed under Kronecker products**
  with $\lambda_{\min}(G\otimes G')=\lambda_{\min}(G)\lambda_{\min}(G')$. So
  $\lambda_{\min}(G_3^{\otimes k})=r^{-3.0759}$ at $r=3^k$ and $\inf\lambda_{\min}\cdot r^2=0$:
  **$\lambda_{\min}=\Omega(r^{-2})$ is false for the matrix problem.**
- **Proposition 2 (Proved): the $\zeta_8$ is a gauge artefact --- there is no $\Z[\zeta_8]$
  classification problem.** $G_3$ violates R23's cycle-gain parity rule, so it is not a stabilizer
  Gram; and the parity rule is *equivalent* to "$G$ is conjugate **by a diagonal unitary** to a matrix
  with all entries in $\Z[i][\tfrac12]$". The object that genuinely arises is a **$\Z[i]$-matrix with
  diagonal $2^m$**, not a $\Z[\zeta_8]$-matrix with diagonal $1$. **So Taylor/Greaves' restriction to
  imaginary *quadratic* rings was never the obstruction**, and my framing of the open problem to the
  user was wrong.
- **Theorem B (Proved): the parity rule does not save the bound either.** Exhaustive at $r=4$ over the
  parity-legal alphabet with scales $j\le4$: a positive definite $G$ with
  $\lambda_{\min}=1.8464\cdot10^{-3}$, i.e. $\lambda_{\min}r^2=0.0295$ and $\beta_{\mathcal P}\ge4.54$.
### R30 FINAL --- Problem R23.5 settled, and the residue is not cyclotomic

- **Theorem C is fully proved and audited.** R26 read a stale 150-line snapshot; the file has carried
  $\S\S5$--$11$ and now adds a $\S6.1$ "Audit notes" written for exactly the two steps I named:
  (a) the realification is an isometry **with no rescaling** ($b(x,y)=\mathrm{Re}\,h(x,y)$ is
  $\Z$-valued, $q$ even, $q(v_l)=q(iv_l)=M_{ll}=2$, spectra equal with multiplicities doubled and the
  eigenvector pairs written out); (b) Witt applied correctly (a norm-2 vector of $\bigoplus L_i$ lies in
  one component since $2=\sum q(x_i)$ with each term even and $\ge0$). **Hypotheses used and no others:**
  $G\succ0$, unit diagonal, off-diagonal moduli $\tfrac12$ or $0$, parity rule --- no straightening, no
  realisability, no Greaves, no bound on $r$. An audit correction *simplified* a branch: Zaslavsky's
  rank formula forces every component unbalanced unicyclic, so there are no trees.
- **The $r=4$ question, answered.** The parity-legal optimum has scale pattern $j=(3,4,2,3,4,2)$, forcing
  $d_l=2$ for all $l$; exhaustively at $n=3$ **the pattern is not realisable at all** --- no four
  stabilizer states carry those six overlap moduli. **So (iv) kills it at the level of the modulus
  pattern, before any phase or determinant argument.**
- **But (iv) is a factor, not the theorem (Theorem D).** A genuine stabilizer $4$-tuple attains
  $\lambda_{\min}r^2=0.545<1$ ($0.437$ at $r=5$), so **(i)--(iv) are jointly insufficient: realisability
  alone does not buy $r^{-2}$.** Constraint (v) closes it on every witness (those spans hold
  $15,60,77,162$ rays and have $\Lambda^+(V)=1$ exactly). **And (iii) is vacuous** --- with the gauge,
  $\det G\ge2^{-mr}$ is automatic.
- **Problem R30.1, with the measurements.** $\beta\le2\iff\lambda_{\min}(G_V)\ge(\dim V)^{-2}$ for every
  **ray-count rigid** $V$. Measured rigid minima $\lambda_{\min}r^2=2.586,\,2.853,\,3.11$--$3.92,\,3.52$--$3.77,\,3.13$--$3.40$
  at $r=2..6$ --- never near $1$. **And every rigid extremiser has all moduli $2^{-3/2}$ or $2^{-2}$,
  never $\tfrac12$: Theorem C's class and the rigid class are DISJOINT --- the case proved is exactly the
  case rigidity excludes.** Correction recorded: ray-count rigidity does *not* force a complete overlap
  graph, and it is the ray-count notion that makes (v) vacuous.
- **Proposition 6 (Verified by the coordinator): the residual class is not cyclotomic at all.** At scale
  $3$ the parity rule forces gains in $e^{i\pi/4}\mu_4$, so each realification block has entries
  $\pm\tfrac14$; hence $G$ realifies to $\tfrac14(4I_{2r}+S)$ with **$S$ symmetric, zero diagonal, entries
  in $\{0,\pm1\}$**, and $\lambda_{\min}(G)=\tfrac14(4+\lambda_{\min}(S))$. I checked the four odd gains
  give $4\mathrm{Re},4\mathrm{Im}\in\{\pm1\}$ exactly. **So the residue is the classical real problem
  "$\lambda_{\min}>-4$ on $2r$ vertices"** --- and that is why Theorem C cannot extend: at threshold $-2$
  the lattice is generated by roots and Witt applies; at $-4$ the generators have norm $4$, there is no
  finiteness theorem, and $\lambda_{\min}\ge-t$ is wild for $t>2$. **The $\Z[\zeta_8]$ classification
  nobody had written would not have helped.**
- **A conjecture that reopens layer 5.** The rigid data is flat-to-increasing in $\lambda_{\min}r^2$
  (local exponent $\approx1.1$, matching R27), and the scale-3 $r=3$ extremiser is rigid and tensorises
  exactly. **If that tower is extremal then $\beta=\log_3(1/0.3169873)=1.0458$ exactly, and the live
  Dicke layer is 5, not 6.**

- *(Earlier state, superseded:)* $\S5$ was written after R26's catch; Theorem C has an explicit constant:
  $\lambda_{\min}(G)\ge\tfrac12\min(3.02\cdot10^{-3},\tfrac4{9(2r+1)^2})=\tfrac2{9(2r+1)^2}$ for $r\ge6$,
  via realification to an even $\Z$-lattice generated by $2r$ roots, then Fiedler plus an unbalanced-cycle
  lemma. **Re-queued for R26.**
- **Theorem D and Observation E --- the decisive split.** Constraints (i)--(iv) of R23 $\S14$ are
  **jointly insufficient**: a genuine stabilizer $4$-tuple achieves $\lambda_{\min}r^2=0.545<1$. But
  constraint **(v) ($\det$-maximality) kills every such witness completely** --- their spans have
  $\Lambda^+(V)=1$. **So (iv) is a factor and (v) is the theorem.**
- **Problem R30.1, the sharp remaining statement.** For $V$ **rigid** (exactly $\dim V$ stabilizer
  rays), (v) is vacuous and $\Lambda^+(V)=\lambda_{\min}(G_V)$, so
  $$\beta\le2\iff\lambda_{\min}(G_V)\ge(\dim V)^{-2}\ \text{for every rigid }V,$$
  with no constant to spare --- and the measured rigid minima give $\lambda_{\min}r^2\in[2.58,3.92]$.
- **Theorem B clause 4 is honestly labelled Conjecture, not Proved:** the measured parity-legal minima
  keep falling as the scale budget grows ($3.41\cdot10^{-2}\to2.37\cdot10^{-4}$ at $r=4$ as $J$ goes
  $2\to8$), so the infimum at fixed $r$ is probably $0$ --- but that is the table talking.
- *(Superseded record of the earlier state:)* **Theorem C had been DOWNGRADED TO *Sketch* (R26).** `30-zeta8.md` ends at $\S4$ with "That is what
  $\S5$ is for"; **$\S5$ does not exist.** The theorem is asserted in the summary with its ingredients
  named but **there is nothing to audit**, and it is the item carrying the whole positive result. My
  earlier record of it as Proved was wrong. Claimed content: the top-scale case is true, without Greaves,, by realifying the
  Hermitian $\Z[i]$-lattice to an **even $\Z$-lattice generated by $2r$ roots**, hence a root lattice,
  then Fiedler plus an unbalanced-cycle lemma. **Strictly contains R23's Theorem 36.** The top-scale
  class is not closed under $\otimes$, which is exactly why C does not extend.
- **The deliverable, and it redirects the programme.** The polynomial rate **cannot come from the
  alphabet**: no condition on entry moduli, phases and arithmetic alone gives $\Omega(r^{-2})$. It must
  come from **realisability** (R23 $\S14$ items (iv)/(v)). And since rigid subspaces tensorise exactly,
  $$\beta\le2\iff\Lambda^+(V)\ge(\dim V)^{-2}\ \text{for every rigid stabilizer-spanned }V,$$
  **a sharp inequality with no constant to spare.** R23's measurements ($\Lambda^+r^2\ge2$) leave a
  factor-$2$ margin, **and that margin is the whole theorem.**

## Route R27 --- the conditioning landscape (`27-conditioning.md`), partial

*(Also cut off at 20:40.)* **Answer to the question I posed: polynomial, clearly, over the whole
measured range $2\le r\le6$; $\beta$ between $1.05$ and $1.5$.** Layer 4 stays excluded, **layer 6 is
live with margin, layer 5 sits exactly on the edge and R27 declines to call it.**
- Sharpest diagnostic: the *local* exponent $\log(\Lambda^+(r)/\Lambda^+(r+1))/\log\frac{r+1}r$ is
  $1.12,2.07,1.19,1.12$ at $r=2,3,4,5$ --- **flat** --- whereas exponential decay $Ac^{-r}$ forces it
  to grow linearly ($\approx2.3$ at $r=5$ on the calibrated constant).
- $\Lambda^+(r)\,r^2$ is **increasing**: $2.00,2.85,2.79,3.35,3.93$ --- so the data support
  $\Lambda^+=\Omega(r^{-2})$ *with room*. And $\Lambda^+r^{3/2}$ is flat at $1.4$--$1.65$, which is
  exactly the layer-5 threshold.
- **Caveat stated once and meant everywhere:** every search returns an *upper* bound on an infimum, so
  numerics can refute polynomiality but never confirm it --- and both approximations err towards
  reporting $\Lambda^+$ **too small**, i.e. towards a fake refutation, and none appeared.
- Proved: $\Lambda^+(2)=1/2$ exactly for all $n$; the fidelity-extremal class has
  $\lambda_{\min}\ge1/4$; codes and coordinate subspaces are useless to the adversary.

## R23 $\S15$ --- **R30's counterexample is not realisable; the missing theorem lives at $r=4$**

- **Theorem 40 (Verified by the coordinator).** $G_3$ is **not** stabilizer-realisable, and neither is
  $G_3^{\otimes k}$. The cycle-gain parity rule, stated sharply: for any cycle
  $\prod_iG_{l_il_{i+1}}=2^{-\sum_id_{l_i}}\prod_iM_{l_il_{i+1}}$ with $M\in\Z[i]$, so
  $\lvert\prod M\rvert^2=2^{2\sum d-\sum j}$; a Gaussian integer of norm $2^k$ is $u(1+i)^k$, whose
  argument is a multiple of $\pi/2$ exactly when $k$ is even; and $2\sum d-\sum j\equiv\sum j\pmod2$.
  Hence $\mathrm{gain}(\text{cycle})\in\mu_4\iff\sum_ij_i$ even. **$G_3$ is a top-scale triangle with
  $\sum j=6$, so its gain is forced into $\mu_4$ --- but $e^{3i\pi/4}\notin\mu_4$.** For
  $G_3^{\otimes k}$, fixing all tensor coordinates but one exposes the same forbidden triangle.
  **Exhaustively verified** over *all* triples of stabilizer states with all three overlaps of modulus
  $\tfrac12$ at $n=2,3,4$ ($256$, $7168$, $89600$ triangles): the gain is $\pm1$ or $\pm i$ every
  single time.
- **Corollary 40.1.** A top-scale cycle of any length has $\sum j$ even, so **every realisable
  top-scale cycle gain lies in $\mu_4$** --- the realisable top-scale class *is* the $\Z[i]$ setting,
  and genuine $\mu_8$ gains occur **only at odd scales**. That is the structural reason the $\zeta_8$
  was a gauge artefact. **R23 withdraws its own Theorem 36 in favour of R30's Theorem C**, which
  strictly contains it.
- **Corollary 40.2: R30's $\inf_k\lambda_{\min}(G_3^{\otimes k})r^2=0$ says nothing about $\Lambda^+$.**
  The whole counterexample family is outside the realisable class, and **the matrix relaxation
  separates from realisability already at $r=3$.**
- **Proposition 41 --- where the separation begins, and it is a concrete target.** At scale $j=3$, odd
  cycles have gain in $e^{i\pi/4}\mu_4$; minimising over the *legal* gains for a scale-3 triangle gives
  $\cos\phi=-2^{-1/2}$ and $\lambda_{\min}(G)=1-\tfrac1{\sqrt2}\cos\tfrac\pi{12}=0.3169873$, **exactly
  the exhaustively measured $\Lambda^+(3)$** (I re-derived the cubic and the closed form). So at $r=3$
  realisability and parity-legality **coincide**. At $r=4$ they do not: R30's parity-legal optimum is
  $\lambda_{\min}=0.00184$ ($\lambda_{\min}r^2=0.0295$) against the exhaustive realisable
  $\Lambda^+(4)=0.174660$ ($\lambda_{\min}r^2=2.79$) --- **a factor $95$.** So constraints (iv) (one
  system of affine supports) and (v) ($\det$-maximality) **first bite at $r=4$, and that is exactly
  where the missing theorem lives.**
- **A negative on the lemma I proposed.** Tensor powers of realisable-but-straightenable configurations
  are *not* always straightenable: rigid subspaces tensorise exactly, and the scale-3 $r=3$ extremal
  span **is** rigid, so $\Lambda^+(3^k)=(3^k)^{-1.0458}$ --- realisable, rigid, not straightenable.
  What kills $G_3^{\otimes k}$ is the parity rule *inside a single factor*, not the tensoring. **The
  missing lemma is scale-and-support-based.**
- **A calibration correction to my own reading of R27 (Verified).** $\Lambda^+r^{3/2}$ flat means
  $\beta=3/2$ *exactly*, and since the exponent is $k/(1+\beta)$, **layer 5 then gives exactly $m^2$ ---
  no gain** --- while layer 6 gives $m^{2.4}$. **So on current data the honest target is layer 6**;
  layer 5 is live only if the true $\beta$ is the smaller $1.0458$ that the proved witnesses give.

## Route R24 $\S11$ --- **the capstone barrier: the computable part of the theory is empty**

- **R29's Theorem 4 independently verified (a second time), and strengthened.** R24 agrees with R26 on
  both flagged steps --- the budget is used to the last unit, $C_\mu$ spanned by $p+\lvert R\rvert=r$
  states **exactly**, with no slack in either direction; and the isolation is a singleton *before*
  $(\Z/4)^p$ is invoked, so **the character step is redundant**. **New consequence: the four phases
  $i^t$ are never used, so the theorem holds on the reduced alphabet $\{e_x\}\cup\{e_x+e_y\}$.**
- **A caveat R24 insists on keeping, and it is right to.** The matching $2r+1$ is attained only against
  the *internal* variety; the ambient truth is strictly larger, and at $r=1$ it is exactly **twice**
  $2r+1$ ($\alpha(n)=6$ against $3$). **So "the loose regime is cheap" is proved for the device, not
  for the truth.**
- **Conjecture 6 answered negatively by its own author.** Only two rows of R24's table were genuinely
  loose, and both read exactly $2r+1$; the apparent growth was the boundary $2r=m$ moving through the
  table. R24 has relabelled it and marked "the algebraic route closes outright" as **not triggering**.
- **Theorem 9 (Verified by the coordinator).** For any finite family $\mathcal L$ of linear forms, the
  diagonal flattening $A_{\mathcal L}(\psi)=\mathrm{diag}(\ell(\psi))$ --- which is non-$GL$-natural and
  escapes *both* previous barriers --- satisfies
  $$\mathrm{rank}\,A_{\mathcal L}(\psi)/\rho\ \le\ 2\cdot\tfrac{2^n}{2^n+1}\ <\ 2 .$$
  Proof: stabilizer states are a projective $2$-design, so Paley--Zygmund gives
  $\Pr_s[\ell(s)\ne0]\ge(d+1)/2d$ and hence $\rho\ge\frac{d+1}{2d}\lvert\mathcal L\rvert$, while
  $\mathrm{rank}\le\lvert\mathcal L\rvert$. **Every diagonal flattening certifies at most $\chi\ge2$**,
  and measured ratios are *below $1$* at $W_n$ and $D^n_2$ --- they are sparser than a typical
  stabilizer state. **This is R7's fibre-counting barrier in determinantal form, the two being dual
  under double counting**, and it shows R18's Question R18.1 asks for the wrong object: the $r\rho_1$
  in it is exactly the quantity capped at $2$.

### **The barrier, and it is of a new kind**

Split every quantity into **admissible** (computable without knowing $\chi$: $\rho_1$, $r\rho_1$,
$\Sigma^{\mathrm{int}}_r$) and **realisable** ($\rho_r$, $I(\Sigma_r)$, $\mathrm{cdeg}_r$).

- Admissibility is **decidable** (R29's Thm. 2 is a matching formula; $\rho_1$ is one Clifford orbit).
- Admissibility is **provably worthless three times over**: capped at the tensor rank for $GL$-natural
  maps, at $2$ for diagonal maps, and --- the sharp one --- **unsound, not merely lossy**. At
  $S=\{\lvert x\rvert=2\}\subseteq\F_2^5$ there is an explicit degree-$\le9$ form vanishing on
  $\Sigma^{\mathrm{int}}_2(L_S)$ and nonzero at $D^5_2$: **an admissible "certificate" that
  $\chi(D^5_2)>2$, which is false.** Infinite gap: $\mathrm{cdeg}^{\mathrm{int}}_2\le9$ against
  $\mathrm{cdeg}_2=\infty$.
- All content is in realisability, and by R29's Prop. 1 **possessing $I(\Sigma_r)$ *is* possessing
  $\chi$.**

> **Barrier (R24).** *Admissibility is decidable and gives nothing; realisability carries everything,
> and no equation-based method sees it, because verifying that a candidate form vanishes on $\Sigma_r$
> is equivalent to deciding $\chi\le r$.* **Not an efficiency ceiling, not a degree bound --- a
> statement that the computable part of the theory is empty.**

**This has the same shape as R30's Kronecker-closure result and R23's Propositions 29/32/39, and it is
the round's unifying insight: every relaxation that can be checked is either capped or unsound, and the
gap is always realisability.** Question R24.3 replaces R18.1 and R24.1: a $\mathrm{poly}(n)$-degree
constructible family with a *proof* of vanishing on all of $\Sigma_{r(n)}$, $r(n)=\omega(n)$, nonzero at
$D^n_2$ --- no degree obstruction remains, and the entire difficulty is the second clause.

## R22 addendum V --- an independent proof of the parity rule, and constraint (iv) made usable

- **Theorem 20.1 (Bargmann quantisation) --- a stronger, independent proof of R23's Theorem 40.** Every
  amplitude lies in $2^{-d/2}\Z[i]$, so the gauge-invariant cycle gain is $\Delta\in2^{-D}\Z[i]$ with
  $D=\sum_ad_a$ an integer (each $d_a$ appears twice round a cycle); then $\lvert w\rvert^2=2^{2D-J}$,
  and in the UFD $\Z[i]$, $2=-i(1+i)^2$ forces $w=\zeta(1+i)^{2D-J}$ with $\zeta\in\mu_4$. Hence
  $\arg\Delta\in-\tfrac\pi4J+\tfrac\pi2\Z$. **By unique factorisation rather than alphabet analysis, and
  in cycle form --- every length, every scale profile, not just top-scale triangles.**
- **A finite reduction worth reusing:** Cliffords act transitively so set $s_1=\delta_0$; then
  $\lvert\langle s_1,s_l\rangle\rvert=\tfrac12$ forces $\dim A_l=2$ and $0\in A_l$, so everything lives
  in a space of dimension $\le4$ --- **$n=4$ decides it for all $n$.** All $89\,600$ top-scale triangles
  give gains exactly $\{0,\pi/2,\pi,3\pi/2\}$.
- **Theorem 20.3 --- the Kronecker route dies twice.** The only realisable top-scale triangles with small
  $\lambda_{\min}$ are the $\arg\Delta=\pm\pi/2$ classes, and over $120$ sampled spans each **every one
  straightens to an orthonormal stabilizer basis, $\Lambda^+(V)=1$.**
- **Constraint (iv) in usable form, and this is what alphabet and parity conditions cannot see.**
  Prop. 21.1: $\lvert G_{ll'}\rvert\le2^{e_{ll'}-(d_l+d_{l'})/2}\le2^{-\lvert d_l-d_{l'}\rvert/2}$, so a
  Gram with all off-diagonals $\ge2^{-1/2}$ **forces all support dimensions within $1$ of each other and
  the supports nearly nested** --- and by Lemma 16.1 nested supports collapse into clusters, where one
  quadratic class is orthonormal and two give $\lambda_{\min}\ge\tfrac12$. **Prop. 21.2 (support triangle
  inequality):** by the modular law, $e_{ll'}+e_{ll''}\le d_l+e_{ll'l''}$, hence
  $$\lvert G_{ll'}\rvert\,\lvert G_{ll''}\rvert\le2^{\,e_{ll'l''}-(d_{l'}+d_{l''})/2},$$
  which with a flat third Gauss sum reads $\lvert G_{ll'}\rvert\lvert G_{ll''}\rvert\le\lvert G_{l'l''}\rvert$.
  **CORRECTION (R22's own, and I had relayed the wrong version):** this is **not** ultrametric. In terms
  of $\lvert G_{ll'}\rvert=2^{-j_{ll'}/2}$ it reads $j_{l'l''}\le j_{ll'}+j_{ll''}$ --- the ordinary
  **triangle** inequality, so $\tfrac12j$ is a *metric* on the index set. Ultrametricity is strictly
  stronger and is not shown, so **the connection to Bravyi et al.'s ultrametric class is not
  established.** Worse, the metric condition is **vacuous on the uniform configurations $j\equiv j_0$
  where every extremiser lives** ($j_0\le2j_0$). So constraint (iv) as axiomatised cannot supply the
  factor --- exactly what R30's Theorem D says independently.
- **Two self-corrections, both from too-small searches (the second time in this route).** Its first run
  checked *one* witness span per class and claimed straightened $\lambda_{\min}=1$ for all four; over
  $120$ spans per class that is **false for $\arg\Delta=0$** (worst $0.5$), and the $\arg\Delta=\pi$
  figure was a rank-deficient-QR artefact. Both recorded.
- Layer calibration carried: at the proved witness $\beta\approx1.0458$ the first layer beating $m^2$ is
  $k=5$; at $\beta=3/2$ it is $k=6$. **Layer 6 is the honest target.**

## R22 addendum VI --- **the first realisability-based lower bound on $\lambda_{\min}$**

- **Theorem 22.1 (determinant quantisation), Verified by the coordinator.** For $r$ independent
  stabilizer states with all overlaps non-zero, put $D=\min_a\sum_{l\ne a}j_{al}$ --- a function of the
  Gram's **moduli alone**. Then
  $$\det G\in2^{-D}\Z_{>0},\qquad \det G\ge2^{-D},\qquad \lambda_{\min}(G)>\tfrac1e2^{-D}.$$
  *Proof:* a Clifford taking $s_a\mapsto\delta_0$ forces $d_l=j_{al}$ (non-zero overlap $\Rightarrow0\in A_l$);
  the affine normal form puts every amplitude in $2^{-d/2}\Z[i]$, so every Leibniz term lies in
  $2^{-D}\Z[i]$; $\det G$ is real and positive and a real element of $\Z[i]$ is an integer; then
  $\lambda_1=\det G/\prod_{j\ge2}\lambda_j$ with $\prod_{j\ge2}\lambda_j<e$. Verified over $4563$ random
  admissible tuples at $n=4$, $r=2..6$: $2^D\det G$ a positive integer every time, never $<1$.
  **This is the first lower bound on $\lambda_{\min}$ of a stabilizer Gram that uses realisability rather
  than matrix structure**, and it refines R23's Theorem 31 (a min over $a$ of $r-1$ terms, rather than a
  sum of $r$).
- **Calibration against R30 (Cor. 22.2).** With scales $\le J$, $\lambda_{\min}>\tfrac1e2^{-3J}$ at $r=4$:
  $5.75\cdot10^{-3},9.0\cdot10^{-5},1.4\cdot10^{-6},2.2\cdot10^{-8}$ against R30's measured
  $3.41\cdot10^{-2},1.85\cdot10^{-3},8.88\cdot10^{-4},2.37\cdot10^{-4}$. Consistent throughout, tight to
  a factor $6$ at top scale --- **and R30's observed decay in $J$ is far slower than the arithmetic
  permits.**
- **Exactly why it does not close R30.1.** Theorem 22.1 certifies $\lambda_{\min}\ge r^{-2}$ iff
  $D\le2\log_2r-\log_2e$ (large overlaps); Gershgorin certifies it iff
  $\max_a\sum_{l\ne a}2^{-j_{al}/2}\le1-r^{-2}$ (small overlaps). At uniform $j_0$ these read
  $j_0\lesssim\frac{2\log_2r}{r-1}$ and $j_0>2\log_2(r-1)$. **The entire window between them is
  uncovered, and every known extremiser sits in it ($j_0=1,2$).**

> **The sharpest form of what is missing, and it is now a statement about integers.** The bound wastes
> everything above $2^D\det G\ge1$. On random tuples the observed minimum of that integer is
> $1,6,37,188,1228$ at $r=2,\dots,6$ --- **it grows**. If $2^D\det G\ge e\,2^Dr^{-2}$ can be shown for
> rigid configurations, **Problem R30.1 is settled**. So the remaining question is a lower bound on a
> positive integer determined by the support geometry, not a spectral estimate --- and rigidity is
> exactly the hypothesis that should make that integer large, since it forbids the degeneracies driving
> $\det G$ to its minimum.

## R26 fourth sweep --- Theorem C confirmed; three scope fixes and a search-adequacy warning

| item | verdict |
|---|---|
| R30 Thm C + Lemma 5 | **Confirmed** (one numerical slip, conservative direction) |
| R24 Thm 9 (2-design cap) | **Confirmed** |
| R24 unsoundness example at $W_2(5)$ | **Confirmed**, and clean |
| R22 Thm 20.1 + the $n=4$ reduction | **Confirmed** |
| R22 Thm 20.3 | **Label not earned --- sampled, not proved** |
| R30 Thm D / Obs E | **Confirmed in substance; witness misdescribed** |

- **Theorem C: both flagged steps sound.** The realification is an isometry with **no factor of $2$ or
  $\tfrac12$ anywhere** ($q(v_l)=q(iv_l)=M_{ll}=2$, so the $2r$ basis vectors are genuinely roots), and
  the root-lattice hypothesis is met on the nose ($L$ is even, positive definite, integral and generated
  by roots, so it *equals* its root sublattice and Witt applies). Lemma 5 re-derived and correct.
  **One slip, in the safe direction:** $(16/7)^7=325.95$, not the printed $330.2$, so the true
  $E$-constant is $3.068\cdot10^{-3}$ and R30 slightly **under**-claimed.
- **R24's Theorem 9: the $2$-design really is enough** --- $\E Y^2$ with $Y=\lvert\langle\ell,s\rangle\rvert^2$
  is the *fourth* moment of the overlap, which a projective $2$-design determines exactly, so the step
  does not lean on the $3$-design. **And the identification with R7's fibre-counting barrier is literal,
  not analogical:** R7's "one functional kills at most half of all stabilizer states" is
  $\Pr[\ell(s)=0]\le\frac{d-1}{2d}<\tfrac12$ --- the same inequality read on the fibre instead of the rank.
- **The unsoundness example: Confirmed in exact rational arithmetic.** $\tfrac12\mathbf 1_A$ and
  $-\tfrac12(-1)^{\binom{\lvert x\rvert}2}\mathbf 1_A$ on $A=V_{\mathrm{even}}(5)$ are both certified
  stabilizer states and sum to $\mathbf 1_{W_2(5)}$ **exactly**, so $\chi(D^5_2)=2$; the largest flat
  inside $W_2(5)$ has $4$ points, so every point of the internal variety has support $\le8$ and any
  product of $9$ of the $10$ coordinates vanishes there while equalling $1$ at $D^5_2$. **An admissible
  degree-9 certificate of a false statement.**
- **R22's Theorem 20.3 must be relabelled Measured.** "Proved at $n=4$, sampled" is self-contradictory,
  and $120$ spans per class out of $2\,240$ and $1\,120$ is $5$--$11\%$ coverage --- **yet the conclusion
  drawn is what makes rigidity the sharp hypothesis.** The classes total $3\,360$ triangles; exhausting
  them earns the label.
- **Theorem D: substance confirmed, witness misdescribed.** R26 reproduced the $r=3$ exhaustive minimum
  ($1-\cos\tfrac\pi6$ over all $582\,660$ pairs) and **independently found a genuine stabilizer $4$-tuple
  with $\lambda_{\min}=1-\cos\tfrac\pi{12}$**, so "(i)--(iv) jointly insufficient" stands. But R30's
  parenthetical is internally inconsistent: $d_1=0,d_2=1$ forces
  $\lvert\langle s_1,s_2\rangle\rvert\in\{0,2^{-1/2}\}$, never $\tfrac12$. R26's witness has
  $d=(0,2,2,2)$ and an overlap graph that is a **triangle with one pendant vertex** --- one independent
  cycle, not three.
- **Scope fix:** "exhaustive at $r=3$" means exhaustive at $r=3$ **and $n\le3$** --- three states with
  $d_2=d_3=3$ can span $6$ qubits, so unlike the top-scale case there is **no $n=4$ reduction** here.

> **Search-adequacy datum, and it bears on every $\beta$ measurement in the round.** With an identical
> budget of $4\cdot10^5$ samples, a search **restricted to the $1120$ top-scale candidates found the
> optimum exactly**, while unstructured sampling over all $36\,720$ states reached only $0.1021$ --- a
> factor of $3$ off. **So unstructured sampling at $r=4$ is not adequate, and any $r\ge5$ number
> obtained that way is an upper bound with unknown slack.**

## R30 FINAL --- **the determinant route is dead, and the conjecture is on the record**

- **Theorem F (Verified by the coordinator).** Apply R22's Theorem 22.1 to the scale-3 rigid tower
  $V_3^{\otimes k}$ --- the family R23's Cor. 33.2 already uses, so certainly rigid and realisable. Then
  $\det G=(\det G_3)^{k3^{k-1}}$ with $\det G_3=\tfrac9{16}$, so $\log_2(1/\det G)=0.2767\,r\log_3r$
  while $\lambda_{\min}=r^{-1.0458}$ and $\log_2(1/\lambda_{\min})$ is only $1.0458\log_2r$. I computed
  the table: slack $+0.9,\mathbf{-0.1},-14.3,-78.4,-321.8$ at $r=3,9,27,81,243$ --- **it fails first at
  $r=9$ ($\det G=0.0317<er^{-2}=0.0336$) and then collapses.** The AM--GM step loses
  $2^{\Theta(r\log r)}$, so **no bound of the form $\lambda_{\min}\ge c\det G$ can prove R30.1.**
- **All three of my sub-questions answered together, negatively and for one reason.** The integer
  $N=2^D\det G$ *does* grow, but $\log_2N=D-0.2767\,r\log_3r$ against a requirement of $D-2\log_2r$;
  rigidity raises $N$ by a constant factor, not by $2^{\Theta(r\log r)}$; and **the $\lambda_{\min}>-4$
  regime is *not* tame for the determinant --- the determinant is exactly what collapses on the tower.**
  **R30.1 is a genuinely spectral statement**, and the slack to capture is the one between $\det G$ and
  $\lambda_{\min}$, not the one in $\det G\ge2^{-D}$. (This does not diminish Theorem 22.1, which stays
  the first realisability-based bound and is tight to a factor $6$ at top scale; what is now known is
  where it stops.)

> **Conjecture R30.2, on the record with its evidence.** $\Lambda^+(r)=r^{-\beta}$ with
> $\beta=\log_3(1/0.3169873)=1.0458$ **exactly**, attained by the scale-3 rigid tower; hence
> $\beta<3/2$ and **Dicke layer 5 is live**, layer 6 with wide margin. Evidence: (i) R23's Cor. 33.2
> already gives the *matching lower bound* $\beta\ge1.0458$, so **the conjecture is only that the tower
> is extremal**; (ii) rigid-span data $\lambda_{\min}r^2=2.586,2.853,3.11$--$3.92,3.52$--$3.78,3.13$--$3.40$,
> flat-to-increasing, local exponent $\approx1.1$; (iii) R27 agrees from a different search; (iv) every
> rigid extremiser sits at scale $j=3$, where the tower lives. Refutable only by a rigid $V$ with
> $\log_{\dim V}(1/\lambda_{\min})>1.0458$; none found. **$\beta\le2$ is the safe target, $1.0458$ the
> conjectured truth.**

- R26's sweep-4 corrections all applied: the Theorem D witness re-described consistently (overlap graph a
  triangle with a pendant, one cycle gain, matching R26's independent witness in shape), the $E$-constant
  raised to $3.068\cdot10^{-3}$, and the $r=3$ exhaustion scoped to $n\le3$.
- **Honest process note:** the $n=4$ pattern run was killed by the 2 GiB watchdog, so the
  modulus-pattern non-realisability of $G^\star_4$ stands **exhaustively at $n=3$ only**, and the file
  now says so.

## Route R16 --- generic stabilizer rank (`16-generic-rank.md`), finished: **$c_{\mathrm{sym}}\le0.4426837$**

- **New record, and it is past the $S(10)$ point everyone was quoting.** The envelope is now set at
  $m=13$: $S(13)\le54$, so $c_{\mathrm{sym}}\le\tfrac1{13}\log_254=0.4426837$, and
  $$\chi(\phi^{\otimes m})\le54\cdot2^{0.44269m}\ \text{for every single-qubit }\phi,\qquad
    \chi(D^n_k)\le54\cdot2^{0.44269n}\ \text{for every }k,$$
  and the same for every permutation-symmetric state. Certified table: $S(m)\le15,18,24,36,45,54,86$ at
  $m=8..14$, profiles $(5,3),(5,4),(5,3,2),(5,5,1),(5,5,2),(5,5,3),(5,5,4)$. Round 5/6 had $18,24,31$ at
  $m=8,9,10$ and $63$ at $m=12$. **Re-propagate $0.45850\to0.44269$ and re-optimise the Steiner
  asymptotic again.**
- **Certification standard is the one the round settled on, and stronger:** an independent *structural*
  stabilizer test (affine support by span construction, equal moduli in $\mu_4$, phase exponent
  $\ell+2q$ by GF(2) elimination), then span membership **exactly** --- Gaussian elimination over $\Q(i)$
  with `Fraction` for $m\le13$, and for $m\ge14$ an exact $r\times r$ solve plus verification of the
  coefficient vector against **all $2^m$ coordinates in $\Z[i]$ integer arithmetic**. *No floating point
  in the verdict.* Control random vector: residual $0.98$--$0.9967$.
- **What produced the jump, and it is transferable.** Blocks of size $\le5$ are exactly the "complete"
  ones; the **block-grid reduction** puts the problem in $\C^{\prod(b_j+1)}$ instead of $\C^{2^m}$ ($144$
  instead of $2^{13}$), with the weighting $\sqrt{\prod\binom{b_j}{n_j}}$ making the geometry agree
  exactly; and **richer kernels** $K=\prod f(n_j)\cdot(-1)^{\sum e_{jl}n_jn_l}\cdot\mathbf 1[\sum n_j\equiv\epsilon]$
  (proved stabilizer) --- a parity mask is one stabilizer state worth two products, a cross term worth
  $\le4$, which is the entire saving over $S(a)S(b)$. **Rounds 5/6 had neither.** The binding constraint
  was the *number of blocks*, not the size of the search: every record is three-block.
- **Four blocks: attempted, blocked by enumeration, not refuted.** $18^42^6\cdot3\approx2\cdot10^7$
  kernels, sampled at $0.3\%$. **Highest-value item for a next round**, since $m\ge16$ is unreachable
  with three blocks of size $\le5$, so **four blocks are required to go past $m=15$ at all.**
- **$S(15)\le147$ is NOT claimed** (exact span check incomplete), and is irrelevant: $0.480$ is far above
  the envelope. Targets that would actually move it: $S(12)\le39$, $S(13)\le53$, $S(14)\le73$,
  $S(16)\le135$.

> **An epistemic correction that matters more than the number, and it withdraws a round-6 reading.**
> The exponent fell $0.49542\to0.44269$ in one round with **no new mathematics** --- only a richer
> dictionary and a cheaper encoding --- and round 6's $m=10$ value was $29\%$ above what three blocks
> give in seconds. **So the decreasing envelope carries no information about $c_{\mathrm{sym}}$ until the
> per-$m$ searches are demonstrably converged, and round 6's reading of it as evidence for refuting the
> magic-state conjecture is withdrawn.** Useful marker (Proved): $S(m)\ge\chi(\ket T^{\otimes m})$ and
> QPG give $\chi(\ket T^{\otimes m})\le2^{0.3963m}$, so **any $c_{\mathrm{sym}}<0.3963$ would beat the
> best published magic-state construction** --- we are $55\%$ of the way there from $1/2$.

- Negative results recorded: the $Z^{\otimes m}$ parity split is *worse* ($14+17=31>24$ at $m=10$),
  because each part must buy its own garbage dimensions; the four-way $ZX$ split worse a fortiori.

## R22 addendum VII --- Theorem 20.3 earned, and **fixed scale cannot go asymptotic**

- **Theorem 20.3 is now Proved.** Both small-$\lambda_{\min}$ classes exhausted --- all $2240$ triangles
  with $\arg\Delta=\pi/2$ and all $1120$ with $\arg\Delta=3\pi/2$ --- worst straightened
  $\lambda_{\min}=1.000000$ in every one, every span containing exactly $15$ stabilizer states. By the
  $n=4$ reduction this settles all $n$. **Label history recorded in the file: one-witness (wrong) $\to$
  Measured $\to$ Proved.** So rigidity is now a *proved* sharp hypothesis, not a sampled one.
- **Theorem 25.1 (structure).** $\lvert\langle s_l,s_{l'}\rangle\rvert^2=2^{-3}$ forces
  $\lvert\Sigma_{ll'}\rvert=2^{3/2}$, and as $\Sigma$ is a sum of $2^e$ fourth roots, $e\ge2$. So at scale
  3 distinct supports are $3$-spaces meeting in $2$-spaces, and such a family is either a **pencil**
  (common $2$-space) or lies **inside a common $4$-space**.
- **Theorem 25.2 (pencils are triangle-free).** In a pencil the whole Gram depends only on
  $\phi_l\lvert_W$, and there are exactly $32$ stabilizer phases on a $2$-space; exhausting them, the
  scale-3 graph is **$6$-regular on $32$ vertices and triangle-free**, max clique $2$.

> **Corollary 25.3 --- and it qualifies an inference three routes have been making.** Every
> configuration of $r\ge4$ states with all overlap moduli $2^{-3/2}$ lies, after a Clifford, **on at most
> $4$ qubits, hence $r\le16$. Fixed scale 3 cannot produce an asymptotic family at all.**
> So *"every rigid extremiser sits at scale $j=3$"* --- item (iv) of Conjecture R30.2's evidence, and the
> reason R27 was told to seed at odd scales --- **is necessarily a small-$r$ statement**, and a caution
> against reading small-$r$ extremiser data as evidence about the asymptotic exponent.
>
> **CORRECTION (R30 $\S14$, verified by the coordinator; R22's framing, which I relayed to two routes).**
> R22 wrote that the tower $V_3^{\otimes k}$ "has overlaps $2^{-3k/2}$, i.e. scale $3k$". **It does not.**
> The Kronecker product gives modulus $2^{-3h/2}$ at Hamming distance $h$, so the measured scale profiles
> are $\{3\},\{3,6\},\{3,6,9\}$ at $k=1,2,3$: **the tower contains scale-3 pairs at every $k$**, and every
> multiple of $3$ up to $3k$ simultaneously. So Cor. 25.3 does not apply to it (no conflict), but the
> separation is **not** "fixed scale 3 versus growing scale $3k$" --- it is **constant scale versus a
> scale *metric*** $j_{ll'}=3h(l,l')$.

- **Independent confirmation of the two key values, from the support side.** Exhausting the $n=4$ case
  (the graph on the $7680$ scale-3 partners of $\delta_0$ is $1568$-regular), the triangle scan gives
  $\min\lambda_{\min}=0.316987298=1-\tfrac1{\sqrt2}\cos\tfrac\pi{12}$ and $0.174659938$ at $r=4$ ---
  **exactly R23's $\Lambda^+(3)$ and R30's $\Lambda^+(4)$, reached by affine-support enumeration rather
  than an alphabet search.** Two independent methods, same numbers.
- **Caveat flagged rather than buried:** that triangle scan is **Measured**, capped at $225\,792$ of
  $\approx3\cdot10^9$; it reproduces the known minima but does not certify them. Theorems 25.1--25.3 do
  not depend on it.
- Corrections carried, and one generalised: R22's finite reduction in correct form is
  $n\le\sum_{l\ge2}j_{1l}$, so **$n\le4$ is top-scale-specific** and scale $j$ needs $n\le(r-1)j$.
- **Natural continuation it flags:** Thm 25.1 generalises --- at scale $j$ the supports are $j$-spaces
  meeting in codimension $\le\lfloor j/2\rfloor$, with **odd $j$ giving the tighter constraint**,
  consistent with the extremisers sitting at odd scales.

## R26 fifth sweep --- $S(13)$ confirmed; **Conjecture R30.2 must not be stated as an identity**

- **$S(13)\le54$ Confirmed to the strictest standard yet**, using nothing from R16's pipeline but the raw
  kernels: all $54$ terms certified stabilizer by R26's own structural test, rank $54$ over
  $\F_{65537}$ hence over $\Q(i)$, then the $8192\times54$ matrix **rebuilt exactly over $\Z[i]$** from
  the extracted supports and $\Z_4$ exponents, an invertible $54\times54$ minor solved **exactly over
  $\Q(i)$ with Fractions**, and verified against **all $8192$ coordinates in exact arithmetic**. All
  fourteen Dicke layers pass; control fails at $4211$ of $8192$. **The propagation to $0.44269$ is
  justified.** The block-grid reduction is also sound --- fibre sizes $\prod_j\binom{b_j}{n_j}$ verified
  for all $144$ profiles, which is exactly what makes the weighting an isometry onto $\C^{144}$.
- **Theorem F Confirmed**, crossover at $r=9$ and not before ($0.031676$ vs $0.033559$). **And a pleasing
  consistency neither route noticed:** the $e^{3i\pi/4}$ gain that is *illegal* at scale 2 (Theorem A's
  $G_3$, $J=6$ even) is *legal* at scale 3 ($J=9$ odd) by R22's Theorem 20.1 --- the two theorems fit
  exactly.
- **New structural fact, checked end-to-end for the first time: at scale 3 rigidity is automatic.** Over
  the complete $1080$-ray dictionary with $s_1=\delta_0$ there are $512$ scale-3 states and $57\,344$
  scale-3 triples; **all span distinct subspaces and every one is rigid**, with minimum $\lambda_{\min}$
  exactly $0.3169872981$ at gain $e^{3i\pi/4}$. So rigidity is not a property of the extremiser but of
  the scale --- which makes $\Lambda^+(3^k)\le0.3169873^k$ solid.

> ### **Conjecture R30.2 is REFUTED as an identity --- and I must correct what I reported.**
> - **At $r=2$ it is provably false:** $\Lambda^+(2)=\tfrac12$ exactly (exhaustive over all $710$
>   two-dimensional spans) against $2^{-1.0458}=0.4846$.
> - **At $r=4,5,6$ the round's own upper bounds lie *below* the curve** --- the direction that
>   contradicts equality: $0.174660$ vs $0.2346$, $0.133975$ vs $0.1824$, $0.109288$ vs $0.1489$. The
>   measured local exponents are $1.000,1.0458,1.2583,1.2489,1.2354$: **they agree at $r=3$ only because
>   that is where the constant was calibrated.**
> - So only an *exponent* claim is defensible, and even $\beta=1.0458$ is in tension with the $r\ge4$
>   local exponents unless those witnesses are non-rigid --- and R23's rigid table stops at $r=3$.
> - **And these are precisely the numbers R26 had already found inadequate**: at $r=4$ unstructured
>   sampling reaches $0.1021$ where a structured search finds the true $0.0341$; and since
>   $\Lambda^+=\inf_V\max_{\mathcal S}$, an annealed value is **not even a one-sided bound**. The $r=4$
>   entry is simultaneously the one contradicting the conjecture and the one least secure.
> - **Recommendation adopted:** publish $\Lambda^+(r)\le3^{1.0458}r^{-1.0458}$ plus the two exact values
>   $\Lambda^+(2)=\tfrac12$ and $\Lambda^+(3)=0.3169873$, mark $r\ge4$ as annealed with two-sided error,
>   and state at most "$\beta\in[1.0458,2)$" --- **not an identity. Dicke layer 5 must not be advanced as
>   live on the strength of $\beta=1.0458$.** The cheap decisive fix is a structured exhaustion at $r=4$.

- Envelope withdrawal confirmed complete; the one archival occurrence in `round6/05-computation.md` now
  carries a superseded-note (added by the coordinator; the round-6 record is otherwise left intact).

## R30 $\S14$ --- the pencil dichotomy mapped, and constant scale ruled out in both parities

- **Theorem G (Proved, exhaustive): R22's triangle-free pencil result extends to every odd scale
  reached.** In an exact pencil the Gram depends only on phases restricted to the common $t$-space,
  $t=\lceil j/2\rceil$; those form a group, so compatibility is a Cayley graph and a pencil clique is a
  $D$-clique. Measured: $j=3,5,7$ give groups of order $32,512,16384$, degree $\lvert D\rvert=6,14,30$,
  **triangle-free in all three, max clique 1, pencil cap $r\le3$** --- reproducing R22's $j=3$ numbers
  exactly. The $(2^{t+1}-2)$-regularity pattern suggests it holds for all odd $j$.
- **But the $r\le16$ cap cannot be extended beyond $j=3$.** $e_{ll'}\ge\lceil j/2\rceil$ is codimension
  exactly $1$ only when $\lceil j/2\rceil=j-1$, i.e. $j\le3$, so R22's "two distinct hyperplanes" step has
  no analogue at $j\ge4$.
- **At even scale the cap is outright false --- and harmlessly so (Proved).** For even $j$,
  $\lvert S\rvert=\lvert W\rvert$ forces the phase difference **constant** on $W$, so every even-scale
  pencil is switching-trivial: $G\sim(1-2^{-j/2})I+2^{-j/2}J$ with $\lambda_{\min}=1-2^{-j/2}$ **for every
  $r$**. Constant even scale therefore supports arbitrarily large families with **no cap** --- but they
  are perfectly conditioned ($\tfrac12,\tfrac34,\tfrac78$ at $j=2,4,6$). **Both halves matter: there is no
  general "constant scale is finite" theorem, and where constant scale is infinite it is benign.**
- **Conclusion, and it redirects the continuation.** Constant scale is not where $\beta$ lives, in either
  parity. The asymptotic regime is the **scale metric**, so the right question is **not** "scale $j$ for
  large $j$" but **"which scale metrics $j_{ll'}$ are realisable by one system of affine supports"** ---
  constraint (iv) again, now in exactly the form Theorem F says is required, since no determinant
  argument can reach it.
- Evidence item (iv$'$) replacing the withdrawn (iv): no rigid extremiser at $r\le6$ uses the top scale
  $j=2$ (all entries $j\in\{3,4\}$, already mixed at $n=4$), and the tower is a mixed-scale family with a
  scale metric. Items (i)--(iii) untouched.

## R30 $\S15$ --- **the retraction made rigorous, and $\beta\ge1.1818$**

- **Conjecture withdrawn cleanly.** R30 accepts the refutation in full, records that the $r=3$ agreement
  was the *calibration point* and is not evidence, and now asserts only: **Proved**
  $\Lambda^+(r)\le3^{1.0458}r^{-1.0458}$, $\Lambda^+(2)=\tfrac12$, $\Lambda^+(3)=0.3169873$;
  **Conjecture R30.2$'$** $\beta\in[1.0458,2)$, an exponent range; **Withdrawn** "layer 5 is live", and
  everything of R30's that depended on $\beta<3/2$ with it.
- **Observation H (Proved) --- and it dissolves my own objection.** I argued that annealed values are
  useless because $\Lambda^+=\inf_V\max_{\mathcal S}$ is two-sided. **That vanishes on rigid spans:** if
  $V$ has exactly $\dim V$ stabilizer rays its basis is unique up to phases, so
  $\Lambda^+(V)=\lambda_{\min}(G_V)$ with **no maximisation left to perform**. A rigid witness therefore
  gives a *rigorous* upper bound provided the ray count is verified against a complete dictionary, and
  **annealing becomes only a search heuristic for the witness, never part of the bound.**
  **Recipe for the whole round: every $\Lambda^+$ upper bound can be made rigorous this way.**
- **Theorem H$'$ (Proved).** $\Lambda^+(4)\le0.194314174$, so $\log_4(1/\Lambda^+(4))\ge1.1818>1.0458$.
  Witness: four stabilizer states on $n=4$ with $j=(3,3,4,4,3)$, one orthogonal pair, gains
  $k\equiv j\bmod2$; **its span contains exactly $4$ stabilizer rays, checked by projecting the complete
  $36\,720$-ray dictionary.** Against $4^{-1.0458}=0.234620$. **So the identity is dead by a verified
  object, independently of whether the annealed $0.174660$ survives.**
- **And the swing goes the other way from what I reported.** If the witness tensorises then
  $\beta\ge1.1818$, improving Cor. 33.2's $1.0458$.
  **RETRACTED by R30 itself, and I had propagated it.** R23's *rigid* means exactly $\dim V$ rays
  **and no two orthogonal**; R30's witnesses satisfy only the ray-count half (its $r=4$ witness has one
  orthogonal pair, its $r=7$ has ten). **The ray-count half suffices for Observation H, so every upper
  bound stands** --- $\Lambda^+(4)\le0.194314174$, $\Lambda^+(5)\le0.140890375$,
  $\Lambda^+(6)\le0.082784799$, $\Lambda^+(7)\le0.045333114$, each verified against a complete
  dictionary, and they still refute the identity. **But tensorisation needs the orthogonality half**, so
  no $\beta$ bound follows. Re-run under the full hypothesis ($n=3$, constant scale $j=3$), R30's best is
  **Theorem I: $\beta\ge1.1307$** --- a $7$-dimensional span on $3$ qubits, exactly $7$ rays, all $21$
  overlaps of modulus $2^{-3/2}$, none orthogonal --- with the $r=3$ row reproducing Cor. 33.2 exactly as
  a pipeline check. **R30 notes that both of its over-claims this session came from inheriting a
  definition by its name rather than its statement**, and has added the one-line guard.

> **COORDINATOR CHECK: the retraction does *not* touch R27's result.** R27's three witnesses report
> **$0$ orthogonal pairs** at $r=9,10,11$, so they meet R23's full hypothesis and tensorisation applies.
> **$\beta\ge1.7512$ stands and Dicke layers $2$--$5$ remain excluded**, pending R26's independent check
> of the ray counts *and* the orthogonality, which is its queued top item. R30's $\beta\ge1.1307$ is its
> own best and is superseded.

- **Problem R30.3, which the error uncovered and which is worth more than the bound was.** *Does
  ray-count rigidity alone suffice for tensorisation --- if $V$ has exactly $\dim V$ stabilizer rays, does
  $V^{\otimes k}$ have exactly $(\dim V)^k$?* **If yes, R30's ray-count-rigid $r=7$ witness gives
  $\beta\ge1.5899$ and layer 5 dies on its own evidence**; if no, $1.1307$ is its best. One data point
  favours yes (a $2$-dimensional span at $n=2$ with two *orthogonal* rays has $V\otimes V$ containing
  exactly $4$ rays --- the feared entangled combination is not a stabilizer state there), **so R23's
  orthogonality hypothesis may be stronger than it needs to be.** Clean and finite: it needs a
  Schmidt-decomposition argument for the ray-count notion, or a counterexample whose square gains rays.
  consistent with $\S14$'s finding that the asymptotic regime is the scale metric rather than any
  constant scale --- **so a pure scale-3 exhaustion may not reach the extremiser.**
- Process: the `r30_pattern.py` $n=4$ run remains killed by the watchdog and is recorded as inconclusive;
  the $n=3$ non-realisability is exhaustive.

## Route R25 --- $\chi(D^7_2)$ (`25-d72.md`): **not settled; two of four branches closed with proof**

- **Pruning is clean.** R25 confirms it never used the false hull lemma ($\texttt{grep}$ for
  $\binom{}{}$ in its scripts is empty); its $\max\lvert A\cap B\rvert$ table is brute-forced over all
  $26\,387$ flats.
- **Calibration built in and passing, in both directions.** The same stage-A+B code with caps off
  reproduces $\chi(D^5_2)=2$ (both supports full, residual $0$ --- exactly R29's quadratic-level-set
  certificate) and $\chi(D^6_2)=3$ (exhaustive "none" at $r=2$, found at $r=3$). **A search that
  reproduces the known optima is the round's standard, and this one meets it.**
- **Theorem R2 (Proved).** *Every rank-4 decomposition of $D^7_2$ has a support of dimension $\ge5$.*
  Complete vectorised enumeration of support $4$-tuples with $d_{\max}\le4$: $2\,091\,567$ surviving
  triples, **zero** $4$-tuples.
- **Theorem R3 (Proved).** The $d_{\max}=5$ branch reduces to exactly **59** support tuples up to $S_7$
  ($3.1\cdot10^8$ triples scanned), and to **19** after a cap-0 filter built from the established
  $\gamma(3,4)=4$. The cap-0 filter is the strongest single tool the route found.
- **Theorem R4 (Proved).** The $\ge2$-full-support branch **is** "sieve $+$ two merges", indexed by R15's
  Prop. S1 ($2088$ classes up to $S_7$); the mod-4 class $H=K_7$ is **Refuted** (the residual is
  $\mathbf 1_{W_6(7)}$ up to a diagonal Clifford, so $\chi=\chi(W_7)=4>2$). By-product, stronger than
  round 4's: any rank-3 decomposition would need a full-support term, combinatorially and with no phases.
- **The stall is located and the fix specified.** Stage B is fine when a $B$-point is singly covered or a
  2-cell meets both $B$ and $Z$; in the 19 survivors both seeds constrain only the *small* support, so
  three $5$-dimensional terms stay unseeded and the solver falls back to $2^{20}$ phases per term.
  **Fix:** $Q(A)\cong\Z_4^{1+d}\times\Z_2^{\binom d2}$ is a finite abelian $2$-group and "$\phi_l-\phi_j$
  constant on $Y$" is a *homomorphism* condition, so the admissible phase tuples form a **subgroup**,
  computable by Smith form over $\Z_4$. That replaces the blow-up.

> **A correction to R15's table that the papers carry (R25, and it matters).** **$M_2(3)=16$ is not
> proved** --- round 6 verified it only inside the sieve+merge family and for $v\le8$. So the
> "second difference $0$" reading of $M_2=4,10,16$ against $M_3=8,20,36$ **rests on one proved value plus
> two records**, and the inference that the two layers have different growth laws is correspondingly
> weaker than it has been stated.

- **$M_2(4)$ kept strictly separate and not attempted**, correctly: $M_2(4)\ge21$ does not give
  $\chi(K_7)\le4$, and $\chi(K_7)\ge5$ does not give $M_2(4)\le20$.

## R22 $\S26$ --- **the scales are exhausted; everything left is in the gains**

- **Theorem 26.1 (Proved): the scale constraints collapse to metricity.** Fix any base vertex $a$; a
  Clifford gives $d_l=j_{al}$, and $j_{ll'}=d_l+d_{l'}-k_{ll'}$ with
  $k_{ll'}=2\log_2\lvert\Sigma_{ll'}\rvert\in[0,2e_{ll'}]$. Then $k\ge0$ gives
  $j_{ll'}\le j_{al}+j_{al'}$ and $k\le2e\le2\min(d_l,d_{l'})$ gives $j_{ll'}\ge\lvert j_{al}-j_{al'}\rvert$
  --- for **every** base vertex, i.e. $\tfrac12j$ is a metric. **And the modular law adds nothing**:
  substituting the available bounds into $e_{ll'}+e_{ll''}\le d_l+e_{l'l''}$ returns something already
  implied by the triangle inequality.
  > **So R22's Props. 21.1 and 21.2 together *are* the triangle inequality, and the scale metric carries
  > no information beyond metricity.** The question I posed --- which scale metrics are realisable --- has
  > the answer *"metricity is all the scales know"*. **Every further realisability constraint must involve
  > the gains**, and Theorem 20.1 is the one that does. The right question for R23/R30 is therefore not
  > which $j$-matrices occur but **which gain assignments occur on a given $j$.**
- **Theorem 26.2 (Proved): a dictionary that derives R30's odd-scale observation from the support side.**
  Call a pair *flat* if $\lvert\Sigma_{ll'}\rvert=2^{e_{ll'}}$ (no cancellation in the Gauss sum). Then
  $$\text{all pairs flat}\iff j_{ll'}\equiv d_l+d_{l'}\iff j\text{ has a parity potential}\iff\text{every cycle has }J\text{ even}\iff\text{every gain in }\mu_4 .$$
  **Eighth-root gains are exactly the signature of a non-flat Gauss sum** --- supports intersecting in
  more dimensions than the overlap magnitudes require, with cancellation making up the difference.
  Applied to the tower: $j=3h$ on $\{1,2,3\}^k$, and three tuples differing pairwise in one coordinate
  give $J=9$, odd, so $3h$ has **no parity potential** --- the tower is necessarily non-flat and its gains
  are eighth roots. **Two independent derivations of the same structural fact, from the alphabet side and
  the support side.**
- **$\S25$ corrected at source**, with an explicit correction block: Cor. 25.3's hypothesis (*all* pairs
  at scale 3) never applied to the tower, and the separation it establishes is constant scale versus a
  non-constant scale metric. Theorems 25.1--25.3 unaffected. R22 also withdraws its own "generalise the
  dichotomy to general $j$" suggestion, which Theorem 26.1 explains was the wrong continuation.
- **An honest negative on its own scan:** the $n=4$ pair enumeration reports $(1,1,1)$ missing, but it
  **is** realisable ($A_2=A_3=\{0,v\}$ with $\phi_2(v)=0$, $\phi_3(v)=1$) --- the sampler missed it
  because only $60$ of $25\,245$ states have $d=1$. **Third instance of the too-small-search failure mode
  in this route, and the first caught before it was reported as a result.**

## Route R27 FINAL --- **$\beta\ge1.7512$: Dicke layers $\le5$ are excluded, and layer 6 has margin $0.25$**

- **Three verified rigid witnesses at $n=4$**, each checked by projecting the complete $36\,720$-ray
  dictionary onto its span, with the max over bases taken **exactly** (brute force over all
  $\binom{\lvert X(V)\rvert}{r}$ bases; every witness has $\lvert X(V)\rvert\le r+2$):

  | $r$ | $\Lambda^+(V)=\lambda_{\min}$ | rays | $\beta(V)$ | $r^{-3/2}$ |
  |---|---|---|---|---|
  | $9$ | $0.034888$ | $9$ | $1.5272$ | $0.037037$ |
  | $10$ | $0.021416$ | $10$ | $1.6693$ | $0.031623$ |
  | $11$ | $0.015009$ | $11$ | $\mathbf{1.7512}$ | $0.027410$ |

  **All three lie below $r^{-3/2}$ and are rigid**, so by R30's Observation H there is no maximisation
  left, and by exact tensorisation $\Lambda^+(11^k)\le0.015009^k$. **Hence $\beta\ge1.7512$ and
  $$\text{Dicke layers }2,3,4,5\text{ are all EXCLUDED};\quad\text{layer 6 needs }\beta<2,\text{ margin }0.2488.$$**
  I verified every entry. Found by **structured** search (all pairwise overlaps forced into
  $\{2^{-3/2},2^{-2}\}$, which makes pairwise non-orthogonality automatic) --- unstructured annealing
  never produced a rigid witness beyond $r=4$, **which is exactly why $\beta^\ast$ sat at $1.0458$.**
- **My one-sidedness objection does not bite, and R27 says why precisely.** Annealing only *finds* the
  witness; the bound is exact. It also hit the hill-climbing artefact twice (a spurious $\Lambda^+=0$ on
  a dependent-subset plateau), caught both, fixed by seeding the climb with the input basis, and reports
  that no such value appears in any table.
- **Conjecture R30.2 is REFUTED, not merely non-identical.** The tower predicts
  $\Lambda^+(9)\le((3-\sqrt3)/4)^2=0.1005$; the rigid $9$-space gives $0.034888$, **a factor $2.88$
  smaller**, and is an equally legitimate tower seed. **The tower is not extremal** --- which is exactly
  why $\beta^\ast$ moved.
- **The flux law (Proved), which explains R30's $G_3$ from the support side.** A $\Z_4$ Gauss sum over an
  $e$-dimensional space is $2^{e/2}\zeta_8^m$ with $m\equiv e\pmod2$, so
  $\mathrm{flux}\equiv\tfrac\pi4(d_{12}+d_{13}+d_{23})\pmod{\tfrac\pi2}$. Exhaustively: at modulus
  $\tfrac12$ the flux takes only $\{0,\pm\pi/2,\pi\}$; at $2^{-3/2}$ only $\{\pm\pi/4,\pm3\pi/4\}$.
  $G_3$ needs modulus $\tfrac12$ (even sum) with flux $3\pi/4$ (odd): **forbidden**. **"Flux is bought
  with modulus"** --- realisability costs a factor $\sqrt2$ per entry and turns $\beta=3.08$ into
  $1.0458$.
- **$\Lambda^+$ is *not* submultiplicative for non-rigid spans** ($V_0^{\otimes2}$ has exactly $9=3^2$
  rays and $\Lambda^+=0.286475>\tfrac14$ exactly, over all $126$ bases), **so rigidity in Theorem 33 is
  doing real work.**

> **And the trend is the story.** Along the rigid ladder $r=5..11$, $\Lambda^+r^2$ is now **falling**:
> $3.40, 3.23, 3.00, 3.11, 2.83, 2.14, 1.82$, with a fit $\Lambda^+\approx5.6\,r^{-2.31}$ to within $4\%$.
> **If $\beta>2$ the route dies at every layer.** Proving it needs a rigid $V$ with
> $\Lambda^+(\dim V)^2\le1$; the fit puts that at $r\approx55$--$260$, out of reach at $n=4$ (where
> $r\le16$), **so it must be settled by argument, not search.**

- **Caveat R27 puts on the record itself:** the table and ladder live at $n\le4$, where R22's Cor. 25.3
  caps the overlap scale, and the extremal *shape* is not known to be scale-stable. The asymptotic claims
  do not depend on it --- they come from tensor powers of a single rigid witness, where the scale grows
  with $k$.
- Provenance, entry by entry: inner loop **never sampled, always exact**; $r=2$ exhaustive at $n\le4$
  plus a proof; $r=3$ exhaustive at $n=3$ (all $561\,235$ spans) with an untruncated $n=4$ control;
  $r\ge4$ unstructured annealing --- and the structured redo improves $r=6,7,9$ by $18$--$22\%$.
  $\Lambda^+(4)\le0.174660$ (span at $n=3$, $5$ rays, exact over all $5$ bases) **beats R30's $0.194314$**.

## R23 $\S16$ --- **the gains are classified by the Brown invariant, and the constraint bites**

- **Theorem 42 (Proved).** With $\Sigma_{ll'}=A_l\cap A_{l'}$, $e_{ll'}=\dim\Sigma_{ll'}$ and
  $Q_{ll'}=q_{l'}-q_l\lvert_{\Sigma_{ll'}}$ a $\Z_4$-valued quadratic form, the classical $\Z_4$
  Gauss-sum evaluation gives
  $$M_{ll'}=2^{\,e_{ll'}-\rho_{ll'}/2}\,\zeta_8^{\sigma_{ll'}},$$
  **so the edge gain is exactly $\zeta_8^{\sigma}$ with $\sigma$ the *Brown invariant* of $Q_{ll'}$** and
  $\rho$ the rank of its polar form. Consequences: (1) $k_{ll'}=2e_{ll'}-\rho_{ll'}$, so
  $\sigma\equiv\rho\equiv k\pmod2$ --- **this recovers the cycle-parity rule locally, and it is all that
  unique factorisation gives**; (2) **new:** a nondegenerate $\Z_4$-form of rank $\rho$ splits into
  $\rho$ rank-one pieces of Brown invariant $\pm1$, so $\lvert\sigma_{ll'}\rvert\le\rho_{ll'}$;
  (3) cycle holonomy obeys $\lvert\sum_i\sigma_i\rvert\le\sum_i\rho_i$ --- **a bound, not merely a
  parity**; (4) the forms satisfy a cocycle condition on triple intersections.
- **Corollary 42.1 (exhaustive at $n=3$): the constraint bites.** Over all $207\,340$ triangles with
  $s_1=\ket{0^3}$: zero parity violations, as required --- but **six of nine scale patterns realise
  strictly fewer gains than parity allows**, and one survives straightening. On $(2,2,3)$ the gain is
  confined to $\zeta_8^{\pm1}$ and **$\zeta_8^{\pm3}$ never occurs** --- and those are exactly the *worst*
  gains ($\cos\phi=-2^{-1/2}$ gives $\lambda_{\min}(H)=-2\cos\tfrac\pi{12}=-1.9319$ against $-\sqrt2$).
  **Realisability removes the extremal gain from the mixed scale pattern**, and Theorem 42(2) says why:
  those forms have too small a rank to carry a Brown invariant of size 3.

> **The tension this creates is the first constraint coupling the gains to the support geometry.** A gain
> of $\zeta_8^{\pm3}$ requires $\rho\ge3$, i.e. $2e_{ll'}\ge3+d_l+d_{l'}-j_{ll'}$: **the worst gains cost
> intersection dimension.** Large $e$ at fixed $j$ means the supports meet in more dimensions than the
> overlap magnitude requires and the Gauss sum must cancel --- exactly R22's non-flat diagnosis. So
> extremal configurations are forced to be simultaneously **non-flat and high-rank**, and the cost is paid
> in $\sum_ld_l$, the potential of Theorem 31. Consistently, the all-scale-3 pattern realises all four odd
> gains, which is why the $r=3$ extremiser lives there.

- **Problem R23.7, posed for R27/R30:** for which metric scale matrices $j$ and rank vectors $\rho$ is a
  Brown-invariant assignment realisable, and what does $\lvert\sum\sigma_i\rvert\le\sum\rho_i$ force?
  Sub-questions: (a) is the $(2,2,3)$ phenomenon general --- does every *mixed*-scale cycle lose its
  extremal gain? (b) on an all-scale-$j$ configuration, is $\rho$ forced to grow with $r$, and does that
  contradict $\det G\ge2^{-\sum_ld_l}$?
- Corrections recorded by R23 itself: $\beta\ge1.1818$ supersedes its Cor. 33.2; the tower-is-extremal
  reading is Refuted; Theorem 36 withdrawn in favour of R30's Theorem C. **(It has not yet seen R27's
  $\beta\ge1.7512$.)**

## R23 $\S17$ --- **its own Theorem 42(2) refuted, and the last invariant route closes**

- **Self-refuted within one pass, with a clean counterexample I verified.** The rank-two *elliptic
  plane* $q=2(x_1+x_2+x_1x_2)$ on $\F_2^2$ has $\sum_xi^{q(x)}=-2$, i.e. $\rho=2$ and $\sigma=4$ ---
  violating $\lvert\sigma\rvert\le\rho$. **Brown invariants of rank-$\rho$ forms fill the entire residue
  class $\rho\bmod2$ in $\Z_8$ as soon as $\rho\ge2$**, so the "split into $\rho$ rank-one pieces of
  invariant $\pm1$" step is simply false. Correct statement:
  $$\rho=0\Rightarrow\theta=1;\qquad\rho=1\Rightarrow\theta=\zeta_8^{\pm1};\qquad\rho\ge2\Rightarrow\sigma\text{ free subject to }\sigma\equiv\rho\ (2).$$
  Items 42(1), (3) and (4) stand; the holonomy **bound** falls with (2). Corollary 42.1 survives but is
  now explained by *low rank* on the $(2,2,3)$ pattern, **so it does not generalise.**
- **Diagnostics over all eleven of R27's stored extremal bases.** Parity holds with **zero violations**
  on every witness --- Theorem 42(1) $=$ R23 Thm 40 $=$ R22 Thm 20.1 $=$ R27's flux rule, now confirmed
  independently on eleven configurations. But $\lvert\sigma\rvert\le\rho$ fails $2,1,5,11,8$ times at
  $r=6,8,9,10,11$, beginning exactly where $\rho\ge2$ becomes available.
- **My sub-question (b) answered No on both counts, by the same table.** $\rho$ does **not** grow with
  $r$ (mean $1.00,1.50,1.50,1.44$ at $n=3$; $1.00,1.25,2.00,2.11,1.82,1.73,1.38,1.86$ at $n=4$, $r=4$--$11$;
  $\max\rho\le4$ throughout), because large holonomy needs only $\rho\ge2$, not large $\rho$. And
  $\sum_ld_l$ grows only **linearly** ($\approx3r$), so Theorem 31's $\lambda_{\min}\ge e^{-1}2^{-\sum d_l}\approx2^{-3r}$
  is exponentially far from obstructing $\lambda_{\min}\asymp r^{-2.31}$ --- matching R30's Theorem F
  from the determinant side.

> **VERDICT, and it is the round's cleanest structural statement.** After R22's Theorem 26.1 (the scales
> carry only metricity), R30's Theorem F (no determinant argument can reach it), and this section (the
> gains carry only parity plus low-rank rigidity): **no local invariant of the Gram --- scale, gain, or
> determinant --- separates $\beta<2$ from $\beta>2$.** Whatever decides it is **global**: constraint (v),
> $\det$-maximality/straightenability, which is a property of the ambient subspace and not of $G$ at all.
> Three independent routes, closed independently, converging on the same conclusion.

- **R23's recommendation, which I am adopting.** Not more alphabet, parity or rank conditions --- those are
  now three closed routes. Instead: R27's ladder has $\lambda_{\min}r^2$ falling monotonically
  ($3.40\to1.82$, fit $5.6\,r^{-2.31}$) and is built by a *structured* move set. **The decisive question
  is whether that construction is self-similar** --- whether the $r\to r+1$ move iterates indefinitely
  with the same per-step factor. If it does, $\beta>2$ follows by **exhibiting the recursion** rather
  than by bounding any invariant. That is a construction question for R27, not an invariant question.

## R30 $\S17$ --- **Proposition J: where Theorem 33's hypothesis is spent, and how to widen it**

- **Proposition J (Proved) --- the reduction, and it is the machinery the round needed.** Let $V$ have
  exactly $r$ stabilizer rays and let $\psi$ be a stabilizer state of $V\otimes V$. Take its stabilizer
  Schmidt decomposition $\psi=2^{-m/2}\sum_ta_t\otimes b_t$; since $\psi\in V\otimes V$, each
  $a_t\propto(I\otimes\bra{b_t})\psi\in V$ and $b_t\in V$, so **both Schmidt factors are among the
  $s_i$**. Hence (1) **no two orthogonal rays $\Rightarrow m=0$**, every ray of $V\otimes V$ is a product
  and there are exactly $r^2$ --- **this *is* R23's Theorem 33, and the proof shows precisely where the
  hypothesis is spent**; (2) otherwise the extra rays are confined to an explicit finite list
  $2^{-m/2}\sum_t\zeta_ts_{i_t}\otimes s_{j_t}$ over pairwise-orthogonal cliques of size $2^m$ on each
  side --- **testable from the orthogonality graph alone, with no $n$-qubit dictionary.**
  **So R23's hypothesis is sufficient but visibly stronger than necessary**: what is needed is only that
  no member of that finite list is a stabilizer state.
- **Theorem K --- the $k=2$ verdict is yes everywhere checkable.** Complete sweep at $n=2$: all $360$
  ray-count-rigid spans, every one of which has an orthogonal pair (so *none* satisfies R23's
  hypothesis), and **$0$ gain a non-product ray**. And for the $r=7$, $n=3$ witness: $11$ orthogonal
  pairs but **no $4$-clique**, so by Prop. J only $2$-term combinations can arise and the test is
  *complete* --- **$0$ extra rays, $V\otimes V$ has exactly $49$.**
- **And R30 declines to claim $\beta\ge1.5552$.** The induction to all $k$ is not closed: applying
  Prop. J across $V^{\otimes(k-1)}\otimes V$ needs the same test at every $k$, and $V^{\otimes(k-1)}$ has
  plentiful orthogonal pairs. **"Given that I have now over-claimed twice by treating a sufficient
  condition as if it were the theorem, I am stating this one as open."** That is the right call and the
  right reason.
- **Theorem I$'$ (Proved): $\beta\ge1.2410$** under R23's *full* hypothesis --- a $6$-dimensional span on
  $4$ qubits, exactly $6$ rays, none orthogonal, mixed scales $j\in\{3,4\}$,
  $\lambda_{\min}=0.108225965$. Superseded by R27's $1.7512$, but worth keeping as an **independent
  second route to $\beta>1.0458$ from a different witness class.**

> **A caveat on R27's ladder that sharpens the stakes.** R30's Lemma 4 identifies the exact dividing
> line: $\Lambda^+=\Omega(r^{-2})$ holds **iff** $\Lambda^+(r)\ge r^{-2}$ for all $r$, **with no constant
> to spare.** R27's $\Lambda^+r^2$ falling through $2.14,\,1.82$ is therefore approaching the threshold
> $1$ directly --- **layer 6's margin is a factor $1.82$, not the comfortable $[2.58,3.92]$ band the
> earlier data suggested.**

- **Why Prop. J matters more than the bound:** it widens the usable class from "no orthogonal pair" to
  "no Bell-type combination is a stabilizer state", a cheap finite check on the orthogonality graph.
  **Closing the induction in $k$ would make the entire ray-count-rigid class usable** --- exactly the
  widening needed at $r\approx55$--$260$ where exhaustion is out of reach --- and R23's Theorem 42 is the
  right tool, since a new ray in $V^{\otimes k}$ is precisely a gain assignment on the orthogonality
  graph not realisable at level $k-1$.

## R23 $\S18$ --- **THE INDUCTION IS CLOSED (Theorem 44)**

> **Theorem 44 (Proved).** Let $V$ be **ray-count-rigid** (exactly $r=\dim V$ stabilizer rays). If no two
> of those rays **share a Lagrangian**, then for every $k$, $V^{\otimes k}$ has exactly $r^k$ rays, all
> products, $\Lambda^+(V^{\otimes k})=\lambda_{\min}(G_V)^k$, and
> $\beta\ge\log(1/\lambda_{\min}(G_V))/\log r$.

*Proof.* Split a stabilizer ray of $V^{\otimes(k-1)}\otimes V$ across the **last** factor. By
Fattal--Cubitt--Yamamoto--Bravyi--Chuang the state is local-Clifford equivalent to
$\ket{\Phi^+}^{\otimes m}\otimes(\text{product})$, so the Schmidt vectors on each side form a single
orbit of an abelian Pauli subgroup --- any two orthogonal **and** Pauli-related. By R30's Prop. J both
families lie in the respective subspaces, so $m\ge1$ would put two orthogonal, Pauli-related rays inside
$V$. Two stabilizer states are Pauli-related exactly when they share a Lagrangian, and two distinct
states with the same Lagrangian are automatically orthogonal. So the excluded configuration is precisely
"distinct with the same Lagrangian", and $m=0$. $\square$

- **Why this closes what R30 left open.** R30 was right that $V^{\otimes(k-1)}$ acquires plentiful
  orthogonal pairs --- **but the test never has to be applied there.** Splitting off *one* factor puts
  the second Schmidt family inside $V$ itself, so a single base-level condition suffices at every $k$:
  no clique search, no finite list, nothing growing with $k$.
- **It strictly widens R23's own Theorem 33**, whose hypothesis was "no two rays orthogonal". The
  correct hypothesis is **"no two rays share a Lagrangian"**, which permits orthogonal pairs with
  different Lagrangians --- **exactly the widening from no-orthogonal-pair rigid to the whole
  ray-count-rigid class**, which is what the $r\approx55$--$260$ regime needs.
- **The criterion holds on all 39 witnesses the programme has, with zero Lagrangian collisions.**
  **I verified it independently on R27's three:** every state's Lagrangian has exactly $2^4=16$ elements
  and all $9$, $10$, $11$ are **distinct, zero collisions**. So **R27's $\beta\ge1.7512$ and R30's
  $\beta\ge1.5552$ are rigorous for all $k$**, on ray-count-rigidity alone.
- **Caution 1, and it is where the next over-claim would come from.** The largest $\beta_V$ in R27's
  stored hit-list is $1.9923$ at $r=11$ --- **but that span has $41$ rays, not $11$**, so its
  $\lambda_{\min}$ is not $\Lambda^+$ and it is not a witness. The ray-count-rigid entries top out at
  $\beta_V=1.7237$. **The gap between $1.72$ and $1.99$ is precisely the size of the remaining margin to
  $2$, so ray counts must be checked before any $\beta_V$ is quoted.**
- **Caution 2.** Theorem 44's hypothesis is real, not cosmetic: a $V$ containing two rays of one
  stabilizer basis would admit Bell-type non-product rays in $V^{\otimes2}$ and the tensor bound would
  fail. **Searches widening to ray-count-rigid spans must filter on distinct Lagrangians, not merely on
  the ray count.**
- **Methodological note.** R30 and I both expected Theorem 42's cocycle condition to be the tool. It was
  not needed --- the Pauli-orbit structure of the Schmidt vectors does the whole job, and the resulting
  criterion is far simpler than Brown-invariant bookkeeping would have been.

## R27 $\S7$ --- **the ladder is NOT self-similar: Refuted, and it reverses the reading**

- **The premise needed checking first, and it was mine.** I told R27 to "measure the per-step factor,
  your values give $0.9509$". **That number is the first $\lambda r^2$ ratio, not a step factor** --- and
  more importantly the $\S3.0$ witnesses were never a recursion at all: they were found *independently*
  at each $r$ by annealing and share only $s_1=\delta_0$. There was no per-step factor to read off.
- **R27 built the recursion instead**, and it iterates: given rigid $V_r$, adjoin the single stabilizer
  state minimising $\lambda_{\min}$ subject to $\mathrm{span}(V_r,s)$ staying rigid --- exactly $r+1$
  rays verified against the complete $36\,720$-ray dictionary, no orthogonal pair.
- **But it moves the wrong way, from all three seeds.** (i) The per-step factor is **not constant**; it
  drifts *upward* toward $1$ --- the signature of polynomial decay with a *small* exponent, not of a
  geometric recursion. (ii) $\lambda_{\min}r^2$ **increases monotonically** ($3.40\to7.13$ from the
  $r=5$ seed, $2.83\to3.34$ from the $r=9$ seed, $2.85\to7.54$ from the $r=3$ seed) --- the opposite of
  the annealed ladder's $3.40\to1.82$. (iii) The recursion **terminates** well below the $r\le16$ cap,
  always by the same mechanism: every admissible extension makes the span acquire extra rays, **i.e. it
  straightens.** *Fifth instance of straightening killing a construction*, after chains, the
  $\mu$-extremal family, tensor powers of the atom, and $G_3$'s non-realisability.
- **What this costs: the falling $\Lambda^+r^2$ loses its meaning.** It is a property of **independent
  optima at each $r$**, not of any family --- the annealed witnesses are **isolated**, neither reachable
  from below nor extensible upward. Every construction that *provably continues* (tensor powers, greedy
  extension) gives $\beta\approx1.0$--$1.2$.
- **What it does not touch:** $\beta\ge1.7512$ stands, resting on the single rigid $r=11$ witness plus
  exact tensorisation, each tensor power being a genuine family. **Layer 5 remains dead.**
- **The $n\le4$ cap was not the binding constraint** --- the recursions stopped at $r=6$ and $r=11$,
  below the dimension cap, so what stops them is straightening, not the qubit budget. And tensoring a
  fixed seed reproduces that seed's exponent exactly, so it can only deliver $\beta^\ast$ from the best
  seed a search finds, never more.

> **R27's final reading, which I adopt and which reverses what I reported.** **Layer 5 is dead. Layer 6
> needs $\beta<2$ and is now *more likely alive than dead*:** every construction that provably continues
> gives an exponent near $1$, and the only evidence for $\beta>2$ was a fit across isolated optima that
> $\S7$ shows do not form a family. The invariant-side conclusion stands --- no local invariant of the
> Gram separates $\beta<2$ from $\beta>2$ --- and $\S7$ adds that **the natural global object, an
> iterable construction, does not produce $\beta>2$ either. Settling layer 6 needs a genuinely new idea,
> not a better search.**

## Verdicts (other routes)

*(pending: R16, R25, and R20's final referee pass)*
