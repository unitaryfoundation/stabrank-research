# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s42095

## Referee report on S42095 (HALF holds for at most six T states)

Referee: fresh-context subagent, 2026-12-02. Scope: the `## Statement` of S42095 only.
Read: the card; `README.md#01-half-k6` (Lemmas 1 to 5, Computation); `half_cost.py`; `half_cost.log`;
[[S42260]], [[S42261]] and `attacks/auto-S42086-and-count-ball/README.md` (01, 03);
the docstring of `attacks/auto-S42086-and-count-ball/stab_contract.py`. The dossier
`ledger/dossiers/dossier-S42095.md` does not exist yet (not rebuilt); I used `dossier-S42094.md`.
I could not run the script; every check of the code below is by reading it.

### Statement under review

$c^*(k)=\lfloor k/2\rfloor$ for $0\le k\le6$, where $c^*(k)$ is the maximum over images
$\psi\ne0$ of $|T\rangle^{\otimes k}$ and $g\in\mathrm{supp}\,\psi$ of the least codimension, in
the affine hull $P$ of $\mathrm{supp}\,\psi$, of an affine $B$ with $g\in B\subseteq\mathrm{supp}\,\psi$.
Upper bound: Lemmas 1 to 4 and the computation. Lower bound: Lemma 5.

### Check 1: Lemma 1 (form of the images) - holds

By Lemma 1 of S42260, $\psi(z)\propto\sum_x\omega^{|x|}S(x,z)$, $S$ stabilizer on $k+s$ qubits,
$S=i^{c\cdot y}(-1)^{Q(y)}$ on an affine support $A$ in a parameter $y$. Let $V$ be the linear part
of $A$, $D\times0=V\cap(\mathbb F_2^k\times0)$, $\dim D=d$, and pick a complement of $D\times0$ in
$V$; it maps injectively to the $z$ side. So $A=\{(x_0+Lw+Eu,\ z_0+Nw)\}$ with $N$ injective,
$P'=z_0+\mathrm{im}N$, and $\psi=0$ off $P'$. The class of phases $i^{\text{linear}}(-1)^{\text{quadratic}}$
is closed under affine reparametrisation, because mod 4 one has
$\bigoplus_mx_m\equiv\sum_mx_m-2\sum_{m<m'}x_mx_{m'}$. In the parameters $(u,w)$ every cross term
$u_iw_j$ and every $u_iu_j$ has even coefficient, so the odd part $l\in\{0,1\}^d$ of the
$u$-linear coefficients does not depend on $w$; the even part, the diagonal of $Q$ in $u$ and
the cross terms give $(-1)^{\nu(w)\cdot u}$ with $\nu$ affine; the $w$-only factors give $\kappa$,
unimodular up to a constant. With $a(w)=x_0+Lw$ this is $\psi=\kappa\,F(\varphi(z))$, as stated.

One basis per $D$: for $E'=EA$ ($A$ invertible) substitute $u'=Au$; $i^{l\cdot(A^{-1}u')}$ becomes
$i^{l'\cdot u'}(-1)^{\text{quad}+\text{lin}}$ by the same mod-4 identity, so
$F_{E',l,q}(a,\nu)=F_{E,l',q'}(a,T\nu+c)$ with $T$ invertible: an affine change of variables,
which Lemma 2 absorbs. $l\in\{0,1\}^d$ suffices since $i^{2u}=(-1)^u$, $i^{3u}=i^u(-1)^u$;
$q$ without linear part suffices since $u_i^2=u_i$ moves the diagonal into $\nu$.

**Minor 1.** The proof is cited to `attacks/auto-S42084-gadget-cost/README.md#01-gadget-cost`
(pull request 79), which is not in this repository. The in-file sketch plus the derivation
above is complete, so this is a pointer issue only; the paragraph above could be added.

### Check 2: Lemma 2 (pull-back, hull) - holds

$\mathrm{supp}\,\psi=\varphi^{-1}(G)$ with $G=\mathrm{supp}\,F$. For $B\subseteq G$ affine through
$\varphi(g')$ of codimension $c$, $\varphi^{-1}(B)$ is affine, nonempty (contains $g'$), inside
$\mathrm{supp}\,\psi$, and cut out of $P'$ by at most $c$ affine equations. Since
$B'\subseteq\mathrm{supp}\,\psi\subseteq P\subseteq P'$, $\dim P-\dim B'\le\dim P'-\dim B'$ (the
"intersect with $P$" step is vacuous but harmless). The direction is the one needed: the
computation bounds $c^*(k)$ from above. Nothing is lost by measuring codimension in the full
$\mathbb F_2^{k+d}$ rather than in the hull of $\mathrm{supp}\,F$ (that only overestimates).

### Check 3: Lemma 3 (quotient) - holds

Identity, by hand: put $u=u'\oplus v$. Then $|a+Eu|=|(a+Ev)+Eu'|$;
$l\cdot u=l\cdot u'+l\cdot v-2\sum_jl_ju'_jv_j$ in $\mathbb Z$, so
$i^{l\cdot u}=i^{l\cdot u'}i^{l\cdot v}(-1)^{u'\cdot\mathrm{diag}(l)v}$;
$q(u)=q(u')+q(v)+u'^TB_qv$; $\nu\cdot u=\nu\cdot u'+\nu\cdot v$. Collecting,
$F(a,\nu)=i^{l\cdot v}(-1)^{q(v)+\nu\cdot v}\sum_{u'}\omega^{|(a+Ev)+Eu'|}i^{l\cdot u'}
(-1)^{q(u')+(\nu+Mv)\cdot u'}$, which is the stated identity ($B_q$ symmetric). The prefactor is
a unit, so $Z$ and $G$ are $\Gamma$-invariant.

$v\mapsto(Ev,Mv)$ is linear and injective ($E$ has rank $d$), so $\dim\Gamma=d$. If
$B=b+V\subseteq G$ then $B+\Gamma=b+(V+\Gamma)\subseteq G$ is affine, contains $B$ and $g$, so a
minimiser may be taken $\Gamma$-invariant. With $E_J$ ($d\times d$) invertible,
$\Gamma\cap R=\{v:E_Jv=0\}=0$ and $\dim R=k$, so $R$ is a complement and each coset meets $R$
once. For $V\supseteq\Gamma$, $V=\Gamma\oplus(V\cap R)$, hence
$\mathrm{codim}_{\mathbb F_2^{k+d}}(b+V)=k+d-\dim V=k-\dim(V\cap R)=\mathrm{codim}_R(B\cap R)$,
and $B\subseteq G$ iff $B\cap R\subseteq G\cap R$ (as $G=(G\cap R)+\Gamma$). So the cost at $g$
equals the cost in $R$ at the representative of $g$, and the displayed max identity holds.

### Check 4: Lemmas 4 and 5 - hold

Lemma 4. $g+V$ (with $V=\bigcap_{i\le c}\ker f_i$, codimension $\le c$) avoids $Z$ iff every
$w\in Z+g$ has some $f_i(w)=1$; every affine $B\ni g$ of codimension $c$ is of this form. Since
the $f_i$ are unordered, branching on the functionals with $f(w_0)=1$ for one fixed uncovered
$w_0$ is exhaustive. $0\notin W$ because $g\notin Z$. Complete.

Lemma 5. $\mathrm{supp}\,\psi_2=\{00,01,10\}$ by S42261 (weights $2,\sqrt2,\sqrt2$), and its hull
is $\mathbb F_2^2$ (the differences $01,10$ are independent). A tensor product of images is an
image (product Clifford and product stabilizer bra, qubits reordered by SWAPs; Minor 2: not
spelled out). Support $A^m$, hull $\mathbb F_2^{2m}$. A linear $V\subseteq A^m$ projects in each
block to a linear subspace of $\mathbb F_2^2$ inside $A$, i.e. $\{00\}$, $\{00,01\}$ or $\{00,10\}$,
and $V$ lies in the product of these projections, so $\dim V\le m$ and $c_0\ge m$. Padding: by
Lemma 2 of S42260 an image of $k$ T states is an image of $k+1$ with the same vector, so $c^*$ is
nondecreasing and $c^*(2m+1)\ge m$. With the computed maxima this gives equality for
$1\le k\le6$. $k=0$ (Minor 3, not in the log): an image of zero T states is a stabilizer vector,
whose support is affine, so $c^*(0)=0$.

### Check 5: the code - correct

- `rref_subspaces`: pivot set ascending, row $i$ has its lowest bit at $p_i$, free bits only at
  non-pivot positions $j>p_i$. This is the unique reduced echelon basis of its span, so each
  subspace appears at most once; the count `nfun` is accumulated per yielded basis and equals
  $\sum_d\binom kd_2 2^d2^{\binom d2}$ in the log, so each appears exactly once. By hand:
  $3,15,135,2295,75735,4922775$ for $k=1..6$ (Gaussian binomials $[6,d]_2=1,63,651,1395,651,63,1$).
- `pivots`: `row` is the $j$-th row of the $k\times d$ matrix $E$; the xor-basis insertion with
  descending order keeps distinct leading bits, so a nonzero remainder means independence. It
  returns $d$ coordinates with $E_J$ invertible (exist since rank $d$).
- Representatives: `reps` places the bits of $r$ on the non-pivot coordinates, so $a_J=0$;
  index `r | nu << (k-d)` is a linear bijection $R\to\mathbb F_2^k$, so functionals and costs are
  preserved. Different $E$ use different coordinates on $R$; masks are therefore distinct
  "up to coordinates" only, which affects the count of distinct sets but not the maximum.
- Exponent: `aE` $=|a+Eu|$, `lu` $=l\cdot u$, `Q[qm,u]` $=q(u)$ (xor of $u_iu_j$ over the pairs in
  the mask); $e=|a+Eu|+2\,l\cdot u+4q(u)\bmod8$ gives $\omega^e=\omega^{|a+Eu|}i^{l\cdot u}(-1)^{q(u)}$.
  All $l$ and all $2^{\binom d2}$ $q$ are covered.
- Channels: channel $r$ holds $+1$ for $e=r$ and $-1$ for $e=r+4$ ($\omega^4=-1$). `wht` is the
  Sylvester transform $X[\nu]=\sum_u(-1)^{\nu\cdot u}x[u]$ (butterflies on bit $\log_2h$, natural
  order; the reshape/assign/reshape is correct whether `reshape` returns a view or a copy), so
  channel $r$ of the output is the integer coefficient $C_r(a,\nu)$ and
  $F=\sum_rC_r\omega^r$. As $x^4+1$ is irreducible over $\mathbb Q$, $F=0$ iff all $C_r=0$:
  the test `all(ch == 0, axis=0)` is exact. int32 values are at most $2^6$.
- Masks: `weights` has shape $(2^{k-d},2^d)$ with distinct bits $0..2^k-1$; $2^k\le64$ fits
  `uint64`; the OR-reduction over $(A,\nu)$ per $q$ and `np.unique` keep every set. $F\not\equiv0$
  by Parseval ($\sum_\nu|F|^2=2^d\cdot2^d$ for each $a$), so the `Z == full` guard never drops one.
- `cost_mask`: `H[f]` is the set of $w$ with $f(w)=1$; `ok` branches on all $f\ne0$ with
  $f(w_0)=1$ for the lowest $w_0\in W$, as Lemma 4. For each $g\notin Z$ the least $c\le$ `cmax`
  is found, and failure up to `cmax` would record `cmax+1`$=5$; the log shows maxima $\le3$, so
  every $g$ was certified at its true least cost and `cmax=4` is ample.

### Check 6: the log - consistent

- Histograms sum to the distinct counts: $1+2=3$, $1+6=7$, $1+36+18=55$, $1+257+90=348$,
  $1+3206+6250+866=10323$. Cost $0$ occurs only for $Z=\emptyset$, as it must.
- The $k=6$ per-$d$ progress lines are increasing and stop at $d=5$ ($10323$ at $d=5$ and $6$).
- Witnesses checked by hand. $k=2$: $Z=\{0\}$, $g=1$, cost 1. $k=4$: $Z=\{e_1,e_2,e_3\}$,
  $g=e_1+e_2+e_3$, $W=\{e_i+e_j\}_{i<j\le3}$, needs 2 functionals separating 3 points. $k=5$:
  $W=\{e_3+e_4,e_2+e_4,e_2+e_3\}$ plus the same shifted by $e_0$; one functional cannot cover the
  first three (their sum is $0$), two can. $k=6$: $Z=\{6,10,12,18,20,24,34,36,40,48\}$ is exactly
  $\{e_i+e_j:1\le i<j\le5\}$ (0-indexed bits; bit $0$ unused), $g=0$, $W=Z$. Functionals
  $f_1..f_c$ cover $W$ iff $i\mapsto(f_1(e_i),\dots,f_c(e_i))$ is injective on $\{1,\dots,5\}$,
  which needs $2^c\ge5$: cost exactly 3. Its hull is all of $\mathbb F_2^6$ ($0\notin Z$ is
  in $G$, and $G$ contains $e_0,\dots,e_5$), matching "hull dim of G 6".
- The cross-check against pull request 79 ($k\le5$) could not be verified here (not in this
  repository); it is not needed for the Statement.

Could an image of six T states have cost 4? Only if (i) some image is not of the form of
Lemma 1 (no: Check 1), (ii) pull-back or the quotient raised the cost (no: Checks 2, 3), (iii)
some $(E,l,q)$ or point of $R$ was skipped (no: counts and index bijection, Check 5), (iv) a
zero was misclassified (no: exact integer test), or (v) the search under-reported a cost (no:
complete branching; a cost $\ge4$ would show as 4 or 5). I found no such gap.

### Issues

- Minor 1. Lemma 1's proof points to a file of pull request 79 that is not in this repository;
  the in-file sketch is adequate (Check 1 gives the full argument). Suggest pointing to S42260's
  Lemma 1 and adding the closure-under-reparametrisation remark.
- Minor 2. Lemma 5 uses without comment that tensor products of images are images (SWAPs).
- Minor 3. The Statement includes $k=0$, which the log does not cover; trivial (stabilizer
  vectors have affine support).
- Minor 4. "distinct quotient zero sets" counts masks in $E$-dependent coordinates on $R$, so
  it is not a count up to affine equivalence nor of literal sets in a fixed space; the wording
  in the card could say so. No effect on the maxima.

No Major issue.

Verdict: Correct

# 03-referee-s42096

## Referee report on S42096 (HALF confines ball-supported syntheses to the narrow window)

Referee: independent agent (not the prover). Date 2026-12-02.
Judged: the `## Statement` of S42096 as an implication from S42094 (HALF).

### Check 1. Outputs on n copies are postselected-Clifford images

Model of [[S42089]]: up to a nonzero scalar, the result of Clifford gates, stabilizer ancillas and
Pauli postselections applied to $|T\rangle^{\otimes n}$, on $K$ qubits. Model of [[S42260]]:
$\psi\propto(\langle\phi|\otimes I)C(|T\rangle^{\otimes k}\otimes|0\rangle^{\otimes a})$.

Normal form, checked step by step.
- A stabilizer ancilla is $C_0|0\rangle^{\otimes b}$; a $|0\rangle$ adjoined in the middle of the
  circuit can be moved to the start, since the earlier gates act on other qubits.
- A Pauli postselection onto the $\pm1$ eigenspace of a Pauli $P$ is the projector
  $(I\pm P)/2=D^\dagger(|0\rangle\langle0|_1\otimes I)D$ for a Clifford $D$ with $D(\pm P)D^\dagger=Z_1$.
  So it is: Clifford, $\langle0|_1$, adjoin $|0\rangle_1$, Clifford. A postselection that discards the
  qubit is the same without re-adjoining (this is the decomposition used in Lemma N1(d) of the
  proof of [[S42089]]).
- A bra $\langle0|_q$ applied in the middle commutes with every later gate, which acts on other
  qubits, so all bras move to the end.

Hence every output on $n$ copies equals $(\langle0|^{\otimes m}\otimes I)\,C\,(|T\rangle^{\otimes n}\otimes|0\rangle^{\otimes a})$
up to a scalar, and $|0\rangle^{\otimes m}$ is a stabilizer state: an image in the sense of [[S42260]]
with $k=n$. An output on $n_j\le n$ copies is an image of $|T\rangle^{\otimes n_j}$, and the HALF bound
$\lfloor n_j/2\rfloor\le\lfloor n/2\rfloor$, so using $n$ in place of $n_j$ only weakens the conclusion.
(Alternatively, [[S42260]] notes that images of fewer $T$ states are images of more.)

[[S42094]] requires $\psi\ne0$; the summand chosen in Check 2 has a top-layer point in its
support, so it is nonzero. The summand lives on the same $K$ qubits as $\psi$, so $s=K$ in
[[S42094]] and $P=\mathrm{aff}\,\mathrm{supp}\,\psi_j\subseteq\mathbb F_2^K$.

Minor (1a). The card Statement writes $\mathrm{supp}\,\psi_j\subseteq\{x:|x|\le t\}$ without saying
that the $\psi_j$ live in $(\mathbb C^2)^{\otimes K}$; the proof file writes $B(K,t)$. Clear from
context.

Minor (1b). "Satisfies the conclusion of [[S42094]]" should be read with $k=n$ (or the summand's
own $n_j\le n$); both give the bound $\lfloor n/2\rfloor$ used. Only the one summand chosen by the
pigeonhole needs it.

Check 1: passes.

### Check 2. Pigeonhole, exclusion of c > K-2t, density count

Pigeonhole. $\psi=\sum_j\psi_j$ gives $\mathrm{supp}\,\psi\subseteq\bigcup_j\mathrm{supp}\,\psi_j$, so
$\mathrm{supp}\,\psi\cap L_t\subseteq\bigcup_j(\mathrm{supp}\,\psi_j\cap L_t)$ and some $j$ has
$|\mathrm{supp}\,\psi_j\cap L_t|\ge2^{-e}\binom Kt/R$. Correct (no cancellation issue: the union bound
goes the right way).

Exclusion of $c>K-2t$. $U=\mathrm{aff}\,\mathrm{supp}\,\psi_j$, codimension $c$. If $c>K-2t$ then
$K-c\le2t-1$ and $|\mathrm{supp}\,\psi_j\cap L_t|\le|U|=2^{K-c}<2^{2t}<2^{-e}\binom Kt/R$, contradicting
the pigeonhole. Correct; this is exactly where the hypothesis $2^{2t}<2^{-e}\binom Kt/R$ enters.

Density count, case $c\le K-2t$, so $t\le(K-c)/2$. Recomputed:
- $|U\cap L_t|\le|B(K-c,t)|$: projection of $U$ onto an information set $I$, $|I|=K-c$, is a
  bijection $U\to\mathbb F_2^I$ that does not increase weight (proof of [[S42089]], item (2)).
- $|B(K-c,t)|=\sum_{i\le t}\binom{K-c}i\le(t+1)\binom{K-c}t$, since $i\le t\le(K-c)/2$ makes
  $\binom{K-c}i\le\binom{K-c}t$.
- $\binom{K-c}t/\binom Kt=\prod_{i=0}^{c-1}\frac{K-i-t}{K-i}$ and $\frac{K-i-t}{K-i}=1-\frac t{K-i}\le1-\frac tK$.

So $2^{-e}\binom Kt/R\le(t+1)(1-t/K)^c\binom Kt$, i.e. $(K/(K-t))^c\le2^e R(t+1)$, and since
$1\le t\le K/2<K$ makes $\log_2(K/(K-t))>0$,
$$c\le\frac{e+\log_2R+\log_2(t+1)}{\log_2(K/(K-t))}.$$
Correct, and identical to item (3) of the [[S42089]] proof with $R$ and $t+1$ kept explicit.

Check 2: passes.

### Check 3. HALF at a support point, S42088 (1), parity step

Take any $g\in\mathrm{supp}\,\psi_j$ (nonempty). [[S42094]] with $P=U$, $\dim P=K-c$, gives an affine
$B$ with $g\in B\subseteq\mathrm{supp}\,\psi_j$ and $(K-c)-\dim B\le\lfloor n/2\rfloor$. The codimension in
[[S42094]] is measured in the affine hull, which is exactly what the proof uses; no conversion
to codimension in $\mathbb F_2^K$ is needed beyond $\dim P=K-c$.

$B\subseteq\mathrm{supp}\,\psi_j\subseteq B(K,t)$, and [[S42088]] (1) (refereed) gives $\dim B\le t$.
Hence $K-c-\lfloor n/2\rfloor\le t$, i.e. $\lfloor n/2\rfloor\ge K-t-c$, and
$n\ge2\lfloor n/2\rfloor\ge2(K-t-c)$. With the bound on $c$ from Check 2 (it enters with a minus
sign, so an upper bound on $c$ is what is needed) this is the display. If $K-t-c<0$ the
display is trivially true. Correct.

The point $g$ can be arbitrary; the proof does not need $g$ on the top layer (the card
Description says "at a top-layer point", which is harmless).

Check 3: passes.

### Check 4. Asymptotics and numerics

Setting. A family as in [[S42084]] is given for all large even $K$ and all $w\le t_K$; only
$w=t_K$ is used. Then $t=t_K$, $1\le t_K\le K/2$ for large $K$, $t_K/K\to\rho$,
$e=\varepsilon K+o(K)$, $\log_2R=o(K)$, $\log_2(t+1)=O(\log K)$, $n=n_K\le\tau K+o(K)$.

$\rho$. $46010\cdot42895=1\,973\,598\,950$, so $\rho=0.197359895$ exactly and
$2(1-\rho)=1.60528021$ exactly.

Hypothesis $2^{2t}<2^{-e}\binom Kt/R$. $\binom K{t_K}=2^{h(\rho)K-O(\log K)}$, so the right side is
$2^{(h(\rho)-\varepsilon)K-o(K)}$ and the left side is at most $2^{2\rho K}$. By hand:
$-\rho\log_2\rho=0.197360\cdot2.341099=0.462039$, $-(1-\rho)\log_2(1-\rho)=0.802640\cdot0.3171749=0.254577$,
$h(\rho)=0.716616$; $h(\rho)-2\rho=0.321896>0.3$. So $\varepsilon<0.3$ leaves a linear margin
and the hypothesis holds for all large $K$. Correct.

Limit. The display gives
$\tau K+o(K)\ge2(K-t_K)-2(\varepsilon K+o(K))/\log_2(K/(K-t_K))$; the denominator tends to
$\log_2(1/(1-\rho))>0$, so the error is $o(K)$; divide by $K$ and let $K\to\infty$ along even $K$:
$\tau\ge2(1-\rho)-2\varepsilon/\log_2(1/(1-\rho))$. Correct.

$\log_2(1/(1-\rho))$ by hand: $\ln(1-\rho)=\ln0.8+\ln(1.00330013125)=-0.22314355131+0.00329469777
=-0.21984885354$; divided by $\ln2$: $0.317174851$. Agrees with $0.3171748508$ to $10^{-9}$.
$1/0.3171748508=3.1528350924$ (check: $0.3171748508\cdot3.1528=0.9999888696$, remainder
$1.11304\cdot10^{-5}/0.31717=3.50924\cdot10^{-5}$), so $2/\log_2(1/(1-\rho))=6.3056701848$.
Rounding direction: $6.3056702>6.30567018$, and for $\varepsilon\ge0$ a larger coefficient makes
the right side smaller, so $1.60528021-6.30567018\varepsilon\ge1.60528021-6.3056702\varepsilon$.
The rounding is on the safe side (the margin $1.5\cdot10^{-8}$ dwarfs the $10^{-9}$ uncertainty).

Threshold. $0.014\tau<0.02298134-\varepsilon$ means $\tau<1.641524285714\ldots-71.428571428\ldots\varepsilon$.
With $\tau\ge1.60528021-6.30567018\varepsilon$: $65.12290125\,\varepsilon<0.03624407571$, so
$\varepsilon<0.00055654885$ (check: $65.12290125\cdot0.000556=0.03620833$, remainder
$3.5743\cdot10^{-5}/65.1229=5.4886\cdot10^{-7}$). With the rounded constants of the proof,
$0.03624408/65.1229008=0.00055654893$. Either way $\varepsilon<0.00055655$ follows (the stated
value is rounded up, which is the correct direction for a necessary condition). Correct.

Minor (4a), not in the Statement. The card title and the last paragraph of the proof's
Corollary say the window is $\tau\in[1.6053,1.6415)$. The lower end $1.6053$ holds only at
$\varepsilon=0$. The two lines meet at $\varepsilon^*=0.00055655$,
$\tau^*=1.60528021-6.30567018\varepsilon^*=1.6017708$; for example $\varepsilon=0.0005$ allows
$\tau\in[1.60213,1.60581)$. The correct projection to $\tau$ is $\tau\in(1.60177,1.64152)$, and
the exact window is the triangle $1.60528021-6.30567\varepsilon\le\tau<1.64152429-71.42857\varepsilon$.
Recommend fixing the title and the Corollary sentence to $\tau\in(1.6017,1.6415)$ (the
Description of [[S42094]] only says $2(1-\rho)-O(\varepsilon)$ and is fine; the same
$\varepsilon=0$ reading appears in the window "$[0.8026,1.6415)$" of [[S42089]]'s Reading). The Statement itself does
not claim the $\tau$ interval, so this does not affect the verdict.

Check 4: passes.

### Check 5. Scope of the Statement

- First part: hypotheses and conclusion match the proof's Theorem word for word (the proof
  additionally allows $n\le6$, which the Statement leaves to [[S42095]]). It is a conditional:
  it assumes the conclusion of [[S42094]] for the summands, and "(in particular, if [[S42094]]
  holds)" is justified by Check 1.
- Second part: restricted to families "whose summands are supported in $B(K,t_K)$", which is
  exactly what the proof covers. Summands that leave the ball and cancel outside it are not
  claimed (the Description says so explicitly). The quantifiers ($\tau,\varepsilon$ fixed, all large
  even $K$, $\log_2R=o(K)$, density $2^{-\varepsilon K-o(K)}$ at $w=t_K$) are those of [[S42084]].
- The condition $0\le\varepsilon<0.3$ is stated and is what the hypothesis check needs.
- `uses` lists S42094, S42088, S42089, S42163: all used (S42089 for the model and the density
  count, S42163 only for $\rho$). [[S42260]] is in `related`; it supplies the definition of
  image that [[S42094]] uses, which is already reached through S42094's `uses`. Fine.
- Status `proved` with a `proofs` pointer to an existing file. Since S42094 is a conjecture, the
  card is correctly a conditional theorem; the title says "HALF implies", so it is not
  misread as unconditional.

The Statement claims nothing beyond the proof.

Check 5: passes.

### Summary of issues

- Minor (1a): $K$-qubit ambient space of the $\psi_j$ implicit in the Statement.
- Minor (1b): "conclusion of [[S42094]]" to be read with $k=n$ (or $n_j\le n$); harmless.
- Minor (4a): title and Corollary text give $\tau\in[1.6053,1.6415)$; the correct range is
  $\tau\in(1.60177,1.64152)$ (lower end $1.6053$ only at $\varepsilon=0$). Not in the Statement.

No Major issue. The implication HALF $\Rightarrow$ display, the asymptotic bound
$\tau\ge1.60528021-6.3056702\,\varepsilon$ (safe rounding) and $\varepsilon<0.00055655$ are all
verified by hand.

Verdict: Correct
