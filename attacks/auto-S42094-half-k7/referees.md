# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s42097

## Referee report on S42097 (HALF holds for seven T states)

Referee: independent agent (not the prover), 2026-12-02. Scope: the `## Statement` of S42097.
Read: the card; `README.md#01-half-k7`; `half_cost7.py`; `half_cost7.log`; `../auto-S42094-half-cost/half_cost.py`
(`rref_subspaces`, `pivots`, `wht`) and `half_cost.log`; [[S42095]] with
`../auto-S42094-half-cost/README.md#01-half-k6` (Lemmas 1 to 5) and its referee report; [[S42260]];
the Statement of [[S42094]] (from its dossier). I did not run the script; every code check is by reading.

### Statement under review

$c^*(7)=3$, with $c^*$ as in [[S42095]]; hence [[S42094]] (cost at most $\lfloor k/2\rfloor$) holds for
all $k\le7$. Upper bound: Lemmas 1 to 4 of [[S42095]] (refereed), Lemmas 6 and 7, and the computation.
Lower bound: padding, $c^*(7)\ge c^*(6)=3$.

### Check 1: Lemma 6 (basis change) - holds

Let $E'=EA$, $A\in GL_d(\mathbb F_2)$, and substitute $u=A^{-1}v$ (a bijection of $\mathbb F_2^d$).
Then $|a+E'u|=|a+Ev|$. Write $x=A^{-1}v$, $x_j=\bigoplus_iA^{-1}_{ji}v_i$. For bits $y_1,\dots,y_m$,
$\bigoplus y\equiv\sum y-2\sum_{i<i'}y_iy_{i'}\pmod4$: with $s$ ones the right side is
$s-s(s-1)=s(2-s)$, which is $\equiv0$ for $s$ even ($4m(1-m)$) and $\equiv1$ for $s$ odd
($1-4m^2$). Hence, as integers mod 4,
$$l\cdot x\equiv\sum_i c_iv_i+2\sum_{i<i'}b_{ii'}v_iv_{i'},\qquad c_i=\sum_jl_jA^{-1}_{ji}\in\mathbb Z .$$
Put $l'_i=c_i\bmod2$; then $c_iv_i\equiv l'_iv_i+2\lfloor c_i/2\rfloor v_i\pmod4$, so
$i^{l\cdot x}=i^{l'\cdot v}(-1)^{\lambda_0(v)+\beta(v)}$ with $\lambda_0$ linear and $\beta$ a quadratic
form without linear part. Also $q(A^{-1}v)$ is a quadratic polynomial whose diagonal terms
$v_i^2=v_i$ are linear, and $\nu\cdot A^{-1}v=(A^{-T}\nu)\cdot v$. Collecting:
$F_{E',l,q}(a,\nu)=F_{E,l',q'}(a,A^{-T}\nu+\lambda)$ with $q'$ without linear part and $\lambda$ a fixed
vector. This is an affine bijection of $\mathbb F_2^{k+d}$, which maps supports and affine subspaces to
supports and affine subspaces of the same codimension, so $c(E',l,q)=c(E,l',q')$. Note $l'=A^{-T}l$
over $\mathbb F_2$ and $q'$ again has no linear part, so $(l',q')$ is in the enumerated class.

Minor 1. The proof file says "modulo 4 only the linear terms and twice the pairwise products
survive" and passes directly to $l'\in\{0,1\}^d$; the step that the even part of each integer
coefficient $c_i$ goes into $\lambda$ (and the diagonal of $q\circ A^{-1}$ too) is left implicit.
It is the same argument already accepted in [[S42095]], Lemma 1 (and its referee's Check 1).

### Check 2: Lemma 7 and the Consequence - holds

First claim. For a coordinate permutation $\sigma$ of $\mathbb F_2^k$, $|\sigma a+\sigma Eu|=|a+Eu|$, the
parameter $u$, $l$ and $q$ are untouched, so $F_{\sigma E,l,q}(\sigma a,\nu)=F_{E,l,q}(a,\nu)$: a linear
bijection $(a,\nu)\mapsto(\sigma a,\nu)$, cost preserved. $\sigma E$ is a basis of $\sigma D$.

Second claim ($d=k$, $E=I$). With $(\sigma x)_{\sigma(j)}=x_j$, substitute $u=\sigma^{-1}v$:
$|a+\sigma^{-1}v|=|\sigma a+v|$; $l\cdot\sigma^{-1}v=\sum_jl_jv_{\sigma(j)}=(\sigma l)\cdot v$ as integers;
$q\circ\sigma^{-1}$ is again a form without linear part (a permutation of variables sends
off-diagonal monomials to off-diagonal monomials); $\nu\cdot\sigma^{-1}v=(\sigma\nu)\cdot v$. So
$F_{I,l,q}(a,\nu)=F_{I,\sigma l,q\circ\sigma^{-1}}(\sigma a,\sigma\nu)$. Correct.

$d=k$. Every basis of $D=\mathbb F_2^k$ is $IA$, so by Lemma 6 every $(E',l,q)$ has the cost of some
$(I,l',q')$, and by Lemma 7 (choose $\sigma$ with $\sigma l'=1^w0^{k-w}$, $w=|l'|$) of
$(I,1^w0^{k-w},q'\circ\sigma^{-1})$. All $q$ are enumerated, so $l\in\{1^w0^{k-w}:0\le w\le k\}$
with all $q$ suffices. Correct.

$d=k-1$. $D=\ker h$, $h\ne0$; $\sigma D=\ker(\sigma h)$ since $\sigma h\cdot\sigma x=h\cdot x$; $S_k$ is
transitive on vectors of a given weight, so $D=\sigma D_w$ with $D_w=\ker(1^w0^{k-w})$, $w=|h|\in[1,k]$.
For a basis $E'$ of $D$ and the fixed basis $E_w$ of $D_w$: $\sigma E_w$ is a basis of $D$, so Lemma 6
gives $c(E',l,q)=c(\sigma E_w,l',q')$, and Lemma 7 (first claim) gives $=c(E_w,l',q')$, which is
enumerated (all $l$, all $q$). Correct.

The basis: $e_j$ for $w\le j\le k-1$ and $e_0+e_j$ for $1\le j\le w-1$, i.e. $(k-w)+(w-1)=k-1$
vectors. Each is orthogonal to $1^w0^{k-w}$ ($e_j$ with $j\ge w$ lies outside the support; $e_0+e_j$
meets it in two coordinates). They are independent: the first family spans the coordinates
$\ge w$, the second lies in the span of $e_0,\dots,e_{w-1}$ and is independent there (distinct $e_j$
components). So it is a basis of $\ker(1^w0^{k-w})$. For $w=1$ it is $e_1,\dots,e_{k-1}$. Correct.

$d\le k-2$: every subspace through `rref_subspaces`, all $(l,q)$, as in [[S42095]]. Correct.

### Check 3: the code - correct

`zero_masks(k, E, ls, out)`.
- `pivots(E, k)` (refereed) returns $d$ coordinates $J$ with $E_J$ invertible for any basis, not only
  RREF ones, so the non-RREF bases at $d=k-1$ are handled by Lemma 3 of [[S42095]] unchanged.
  `reps` puts the bits of $r$ on the free coordinates ($a_J=0$); `aE[r,u]` $=|a_r+Eu|$ (int64
  `popcounts`, a correct bit loop).
- `idx = r | nu << (k-d)`, flattened row-major from shape $(2^{k-d},2^d)$, so position
  $r\cdot2^d+\nu$ carries index $r+2^{k-d}\nu$: a linear bijection $R\to\mathbb F_2^k$, as in [[S42095]].
- 128-bit masks: `lo` holds $2^{idx}$ for $idx<64$, `hi` holds $2^{idx-64}$ for $idx\ge64$, both
  uint64 (shift of `np.uint64(1)` by a uint64 array); `np.where(zero, lo[None], np.uint64(0))` stays
  uint64; the OR-reductions over axis 1 and `int(a) | int(b) << 64` give bit $idx$ of a Python int.
  For $k=6$ every $idx<64$ and `hi` is $0$. Correct.
- Chunking over $q$: `qm` runs over `range(q0, min(nq, q0+CHUNK))` for `q0` in steps of `CHUNK`, so
  every $q\in[0,2^{\binom d2})$ is processed exactly once; `Q[s,u]` is the xor of $u_iu_j$ over the
  pairs whose bit is set in `qm[s]`. `lu` $=l\cdot u$ as an integer.
- Exponent $e=|a+Eu|+2\,l\cdot u+4q(u)\bmod8$, so $\omega^e=\omega^{|a+Eu|}i^{l\cdot u}(-1)^{q(u)}$.
  Channel $r$ is $[e=r]-[e=r+4]$; `wht` along the last axis is $\sum_u(-1)^{\nu\cdot u}$ with $\nu$ bits
  matched to $u$ bits. $F=\sum_{r<4}C_r\omega^r$ and $1,\omega,\omega^2,\omega^3$ are independent over
  $\mathbb Q$, so `all(wht(ch)==0, axis=0)` is the exact zero test. Values are at most $2^7$ in int32.
  The reshape of `zero` to `(len(qm), -1)` uses the same row-major order as `idx`.
- The per-$d$ progress lines of the $k=6$ check reproduce `half_cost.log` exactly through $d=4$
  ($1,33,373,3094,7313$), where both scripts enumerate the same RREF bases: an independent
  confirmation that the rewritten `zero_masks` (chunks, two-half masks, `popcounts`) produces the
  same zero sets as the refereed implementation.

Job lists in `main`.
- $d=k$: `E = [1<<i]` is $I$ with $u$-bit $i$ on coordinate $i$; `ls = [(1<<w)-1 for w in 0..k]` is
  $1^w0^{k-w}$ in the same indexing; all $q$. Matches Check 2.
- $d=k-1$ (tested after $d=k$, so only $d=k-1$): for $w=1..k$ the basis
  `[1<<j for j in range(w,k)] + [1|(1<<j) for j in range(1,w)]`, all $2^d$ values of $l$, all $q$.
- $d\le k-2$: `rref_subspaces(k, d)`, one RREF basis per subspace (refereed), all $l$, all $q$.
  For $d=0$ it yields `[]`, `pivots` returns `[]`, and the single function is handled.
- `n_fun += len(ls) << (d(d-1)/2)` counts exactly the enumerated triples.

`cost_max` and the search.
- `tables`: `H[f]` is the set $\{w:f(w)=1\}$. `translate` gives $W=Z+g$; $0\notin W$ since $g\notin Z$.
- `ok(R, c, H, n)` is the complete search of Lemma 4: true iff $R$ is covered by at most $c$
  nonzero functionals (any cover contains a functional with $f(w_0)=1$; repetition is harmless).
- `greedy` returns true only if its at most $c$ chosen functionals (all from `range(1, n)`) cover
  $W$; so it only ever proves $c_g\le c$. Its false answers are never used as lower bounds: every
  negative decision is `not (greedy or ok)`, i.e. decided by the exact `ok`.
- Skip rule: for `best >= 1`, $g$ is skipped only if `greedy(W, best)` or `ok(W, best)`, i.e. only
  if $c_g\le$ `best` is proved; such $g$ cannot raise the maximum. Otherwise `ok(W, best)` is false,
  so $c_g\ge$ `best`$+1$ exactly. When `best` $=0$ (no point costed yet, or only $W=\emptyset$) the
  skip is not tried and $c$ starts at $1$, which is a valid lower bound since $W\ne\emptyset$.
- The loop `while c <= cmax and not (greedy or ok)` raises $c$ only after `ok(W, c)` is false, so it
  stops at the true $c_g$ if $c_g\le$ `cmax`, and at `cmax`$+1$ otherwise. Hence `best` is the exact
  maximum of $c_g$ over $g\notin Z$ when it is at most `cmax` $=4$, and $\ge5$ is reported as $5$.
  The log reports maxima $\le3<4$, so every value is exact and no cost $4$ or more occurs.
- `main` skips $Z=$ full only; by Parseval ($\sum_\nu|F(a,\nu)|^2=4^d$ for each $a$) $F\not\equiv0$, so
  this guard never drops a set (consistent with the histogram, Check 5).

Minor 2. The docstring says greedy "proves $c_g\le3$ at most points"; the code proves
$c_g\le$ (current best), which is what is needed. Wording only.

### Check 4: lower bound and scope of the Statement - holds

Lower bound. [[S42095]] (refereed) gives $c^*(6)=3$, attained by $\psi_2^{\otimes3}$ (its Lemma 5).
Padding (tensor one $|T\rangle$, postselect on $\langle0|$, $\langle0|T\rangle=1\ne0$; Lemma 2 of
[[S42260]]: an image of $k$ $T$ states is an image of $k+1$, same vector) makes $c^*$ nondecreasing,
so $c^*(7)\ge3$. The computation also exhibits a quotient set of cost exactly $3$ (Check 5), but
the bound does not depend on it.

Upper bound. Lemma 1 of [[S42095]] puts every image in the form $\kappa F_{E,l,q}\circ\varphi$ with
$0\le d\le k$; Lemma 2 (pull-back, hull) bounds $c^*(7)$ by $\max c(E,l,q)$; Lemma 3 computes each
$c(E,l,q)$ in $R\cong\mathbb F_2^7$; Lemmas 6, 7 (Checks 1, 2) reduce $d=7,6$ to the enumerated
jobs; the computation (Check 3) gives $\max=3$. So $c^*(7)\le3$.

Hence $c^*(7)=3=\lfloor7/2\rfloor$. The Statement of [[S42094]] is "for every image of $k$ $T$
states and every support point, cost $\le\lfloor k/2\rfloor$", i.e. $c^*(k)\le\lfloor k/2\rfloor$;
with [[S42095]] ($k\le6$) it holds for every $k\le7$. The Statement claims exactly this and
nothing more ($k=8$ is not claimed; the Reading "no image of seven $T$ states has cost $4$" is
the same fact). `uses: [S42095, S42260]` covers the lemmas and the definition.

### Check 5: consistency of the log - holds

- Function count, by hand: $\sum_{d\le5}\binom7d_2 2^d2^{\binom d2}=1+254+21336+755904+12094464
  +87392256=100264215$; $d=6$: $7\cdot2^6\cdot2^{15}=14680064$; $d=7$: $8\cdot2^{21}=16777216$;
  total $131721495$, as logged. Gaussian binomials $[7,1]_2=127$, $[7,2]_2=2667$,
  $[7,3]_2=11811$ match the "subspaces" column. $k=6$ check: $1+126+5208+89280+666624+6\cdot2^5\cdot2^{10}
  +7\cdot2^{15}=1187223$, as logged.
- Histograms: $1+42737+301396+5917=350051$ ($k=7$) and $1+2954+4992+881=8828$ ($k=6$) equal the
  distinct counts, so the full set never occurred (as Parseval requires). Cost $0$ only for
  $Z=\emptyset$, as it must (a nonempty $W$ needs a functional).
- Progress counts are nondecreasing; $d=7$ adds no set, as stated.
- $k=6$ check: maximum $3$ with the same witness as [[S42095]], $Z=\{6,10,12,18,20,24,34,36,40,48\}
  =\{e_i+e_j:1\le i<j\le5\}$, $g=0$. The distinct count ($8828$ against $10323$) and histogram
  (e.g. $881$ against $866$ sets of cost $3$) differ from `half_cost.log`, because $d=5,6$ use fewer
  and non-RREF bases and masks live in $E$-dependent coordinates of $R$; only the maxima are
  invariant. Through $d=4$ the counts agree exactly (Check 3).
- $k=7$ witness, checked by hand: $Z=\{e_i+e_j,\ e_0+e_i+e_j:2\le i<j\le6\}$ (e.g. $12=e_2+e_3$,
  $13=e_0+e_2+e_3$, $96=e_5+e_6$, $97=e_0+e_5+e_6$; $20$ points), $g=0\notin Z$, $W=Z$. Functionals
  $f_1..f_c$ cover $\{e_i+e_j\}$ iff $i\mapsto(f_t(e_i))_t$ is injective on the $5$ indices, which
  needs $2^c\ge5$, so $c_0\ge3$; three functionals injective on $e_2..e_6$ and vanishing on $e_0$
  also cover the shifted points. Cost exactly $3$.
- The log is curated (command headers added, "costed N" progress lines removed, as it says).

### Issues

- Minor 1. Lemma 6: the passage from integer coefficients to $l'\in\{0,1\}^d$ (even parts and the
  diagonal of $q\circ A^{-1}$ go into the linear shift $\lambda$) is implicit. Check 1 writes it out.
- Minor 2. Docstring of `half_cost7.py`: greedy proves $c_g\le$ current best, not "$\le3$".
- Minor 3. The proof file could record that the $k=6$ check matches `half_cost.log` count for
  count through $d=4$; that, not the final counts (which differ for coordinate reasons), is the
  evidence that the new `zero_masks` reproduces the refereed one.
- Minor 4 (outside the Statement). The generated dossier of [[S42094]] cites the attempt as
  `attacks/auto-S42094-half-k7/README.md`; in this worktree the proof file is `README.md#01-half-k7`
  and there is no README yet. Check the pointer when the round is folded.

No Major issue. An image of seven $T$ states with cost $4$ would require a form outside Lemma 1,
a cost increase under pull-back or quotient (excluded in [[S42095]]), a triple missed by the
symmetry reduction (excluded by Checks 1, 2), a misclassified zero (exact test), a skipped or
under-costed point (exact search, greedy only for upper bounds), or a mask bit lost in the
128-bit encoding (Check 3). I found none.

Verdict: Correct
