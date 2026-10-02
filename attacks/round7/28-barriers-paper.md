# R28 --- the barriers paper (`writeup/barriers/main.tex`)

## Summary

Mandate: a third, self-contained paper recording the barriers this programme has proved,
organised as four independent families of technique, each provably capped, plus the one
method that is not. Deliverables: `writeup/barriers/main.tex` (compiles clean, pure ASCII),
`writeup/barriers/NOTES.md` (statement $\to$ route $\to$ script audit map), this log.

Status: **complete**. Paper compiles with 0 errors, 0 warnings, 0 over/underfull boxes,
0 undefined references. See the build log line recorded in $\S4$ below.

## 1. Sources read

* `attacks/round7/00-brief.md` (notation, memory rules).
* `attacks/round7/REPORT.md` in full (coordinator labels Verified / Plausible / Refuted).
* Route files: `18-equations.md`, `19-eta-vs-eps.md`, `21-tcount.md`, `24-sos.md`,
  `23-amplitude-accounting.md` (for the open door), `22-robust-dicke.md` (Conjecture C),
  and `attacks/round6/02-many-terms.md`, `07-fibre-counting.md`, `13-literature-check.md`.
* House style, macros and bibliography: `writeup/wstate/main.tex`, `writeup/dicke/main.tex`.

## 2. Design decisions

1. **No duplication of proofs already in the companions.** Where a statement is already in
   `writeup/dicke/main.tex` or `writeup/wstate/main.tex` the barriers paper states it and
   cites the companion by number for the proof. Proofs are reproduced here only when
   (a) the statement is not in either companion (Theorem R robust flattening bound, the
   local rank barrier, the tensor rank of a Dicke state, no border phenomenon, apolarity,
   the $m^2$ counting proposition), or (b) the proof is one line and the paper's argument
   turns on it (efficiency principle, exponent formula, orbit barrier, moment barrier,
   amplitude accounting).
2. **Label discipline.** $\S1.4$ of the paper is a provenance subsection naming the exactly
   two statements that are quoted with their proofs only in the cited source:
   the $\eta^\ast$ upper bound (R19 Theorem 4 / Dicke Theorem 7.17--7.20, coordinator label
   *Plausible*, two independent derivations per R20 flag F-12) and the certificate-degree
   bound (R24 Theorem A, *Plausible*). Nothing marked Plausible is stated as a theorem of
   this paper.
3. **Never "$\lfloor n/2\rfloor+1$ is the best known bound".** The record is stated as
   $\Omega(m^2/\log^2m)$ at constant error (MT as sharpened by GKW fn. 8) in the
   introduction and again in $\S5$.
4. **Corrections section ($\S7$).** Seven items, each with what was claimed, why it is
   false, and what survives.

## 3. Section structure of the paper

1. Introduction (the four caps, the open door, provenance)
2. Preliminaries (follows `\cite{LabibW}`; stabilizer-preserving maps, $\chi_\delta$, $\xi$, $F$)
3. Substitution mechanisms: the cap is $O(n)$
4. Equations and flattenings: the cap is the tensor rank
5. Reductions: the cap is $m^2$
6. Moments of the stabilizer ensemble: the cap is nothing
7. What was tried and broke
8. The door that is open: amplitude accounting
9. Summary

## 4. Build

`cd writeup/barriers && latexmk -pdf main.tex`. Final build recorded below.

* 2026-09-12, final: `latexmk -C` then a full rebuild --- **21 pages, 0 errors, 0 warnings,
  0 over/underfull boxes, 0 undefined references**; pure ASCII
  (`LC_ALL=C grep -c '[^ -~]' main.tex NOTES.md` gives 0 for both).

## 5. Notes for the next editor

* **Citations to the companions are by name, not by number.** `writeup/dicke/main.tex` was being
  edited by another route while this paper was written (its numbering shifted twice during the
  session: `rem:paulibeta` became `prop:paulibeta`, section numbers moved), so numeric citations
  would have gone stale. `writeup/barriers/NOTES.md` carries the name-to-label mapping for both
  companions; converting to numbers is a mechanical final pass once both are frozen.
* **Two statements are quoted and not re-derived** (paper $\S1.4$, category (c)): R19's
  $\eta^\ast$ upper bound (coordinator label *Plausible*; R20 flag F-12 records a second
  independent derivation) and R24's Theorem A (*Plausible*). Neither is a proof ingredient
  anywhere else in the paper. If R26's adversarial verification changes either verdict, only
  $\S3.5$/$\S3.6$ and $\S4.11$ are affected and nothing else moves.
* **Proposition 7.1 ($32/31$)** is the one place where a companion statement is *refuted*: it
  answers the Dicke paper's `prob:flatH` negatively for even $k$. The two extremal states are
  constructed explicitly here and the ratio is proved by hand; only the claim that they are
  *fidelity maximisers* of $D^n_2$ rests on R22's classification (exhaustive for $n\le8$), and
  that dependence is stated inside the proposition. The Dicke paper should be updated.
* **Proposition 5.2** (generic-subspace certificates capped at $m^2$) is the coordinator's
  proposition with the measure/net computation written out, giving the explicit constant
  $\tau_{1/3}\ge\frac13\sqrt d$ for $d\ge n^2$. Corollary 5.3 (the MT chain) is then a
  specialisation, which removes the need to rely on the "most states" reading of GKW Thm 4.1.
* **Remark 3.7** (capture degree and the radius-2 ball) was added so that $\S8$'s claim about the
  sharpness of amplitude accounting against the $\pm$-pairing adversary has an antecedent.


## 6. Second pass (coordinator's four updates, 12 Sept ~20:00)

All four applied; see `writeup/barriers/NOTES.md` $\S$"Coordinator updates" for the item-by-item map.
The two that changed the mathematics:

* **A new lemma, proved here: $F(D^n_2)=\frac{225}{32}\binom n2^{-1}$ for every $n\ge6$, with the
  fidelity maximisers classified.** This was the coordinator's requested repair of my weakest link
  (Prop. 7.1 depended on an $n\le8$ exhaustion while the counterexample needs $n\ge11$, so
  "restrict to $n\le8$" was not an available option). Proof: for an affine $A$ of dimension $d$, its
  weight-2 points form a graph $H$ with $t=\dim\mathrm{Span}(E)$; the difference space
  $W=\mathrm{Span}\{e+f\}$ has dimension $t$ or $t-1$ according as $H$ is non-bipartite or
  bipartite (the cycle space contains an odd-cardinality element iff $H$ has an odd cycle), and
  $W\subseteq V$ forces $d\ge\dim W$. Then $b\le\binom{t+1}2$ resp. $\lfloor(t+1)^2/4\rfloor$,
  and the two profiles $\binom{d+1}2^2/2^d$ and $\lfloor(d+2)^2/4\rfloor^2/2^d$ peak at
  $225/32$ ($d=5$, $E=K_6$, $A$ the even-weight subcube of a 6-set) and at $81/16$ respectively.
  **Verified exhaustively over every affine subspace of $\F_2^n$ for $n\le7$**
  (`scripts/r28_f2max.py`, log `attacks/round7/logs/r28_f2max.log`): max $=7.031250=15^2/2^5$ from
  $n=6$ on, linear and non-bipartite; bipartite branch exactly $5.0625=81/16$; per-dimension maxima
  $1,2,4,4.5,6.25,7.03125,6.8906$ matching the predicted profile. Note $F(D^5_2)=10^2/(16\cdot10)=5/8$
  and $F(D^6_2)=225/(32\cdot15)=15/32$, both agreeing with the Dicke paper's table.
* **Proposition 8.3 is therefore unconditional**, and it refutes `prob:flatH` of
  `writeup/dicke/main.tex` for even $k$ with the sharp constant $32/31$. It has been promoted out of
  the "what broke" section into $\S8$, where the corrected inequality $\mathrm{cap}_M\le C\,MF$ is
  what the amplitude accounting actually consumes.

Also: Theorems 3.5 and 4.11 upgraded after R26's confirmation; the certificate-degree/$\beta_r$
comparison corrected (exact at $\Sigma_1$, sharpens $\Sigma_2$ to $\ge31$, factor $9.6$ short at
$\beta_3=1500$); the spherical-cap estimate promoted to Lemma 5.2 with a proof; the independence
claim downgraded to a labelled judgement; extent constants fixed. The paper inherits nothing from
the false lemma at `dicke/main.tex` line 871 (no tile or $M_k(r)$ result is cited).

**Final build: 23 pages, 0 errors / 0 warnings / 0 over- or underfull boxes / 0 undefined
references, pure ASCII.**


## 7. Third pass (coordinator's updates of ~20:15)

* **Citation conversion done.** `Dicke` frozen at 59pp (twelfth pass) and `LabibW` stable, so all
  name-based citations are now numbers. `writeup/barriers/NOTES.md` carries a three-column
  conversion table (name used in the first draft / number now cited / label), so any future
  renumbering is a mechanical re-application. The three content changes R20 still expects in
  `Dicke` renumber nothing.
* **$S(m)=2^{0.45850m}$: no site.** The barriers paper quotes no uniform upper bound, so the
  exponent's two moves this round do not touch it. Recorded in NOTES so nobody adds a stale one.
* **$\S8$ now ends on the reduction, not on an open problem.** New: Cor. 8.6 (if
  $\Lambda^+(r)=\Omega(r^{-\beta})$ then $\chi\ge(c\xi)^{1/(1+\beta)}$, hence
  $\chi(\ket T^{\otimes n})=2^{\Omega(n)}$ --- **any** polynomial rate gives Bravyi--Gosset);
  Prop. 8.7, R23's determinant theorem, proved in full here ($DGD$ is positive definite Hermitian
  over $\Z[i]$, so $\det\ge1$; AM--GM on the remaining eigenvalues gives
  $\lambda_{\min}\ge e^{-1}2^{-\sum d_l}$); Prop. 8.8, the reduction $G=I+\frac12A$,
  $G\succ0\iff\lambda_{\min}(A)>-2$, with the root-lattice classification giving the Dynkin rate
  $1-\cos(\pi/h)=\Theta(r^{-2})$, **labelled a sketch**; Conj. 8.9; Problem 8.10.
  R23's caveat is stated twice: integrality alone gives only the exponential bound, because
  $\det(A+2I)\ge1$ *is* Prop. 8.7 in the graph case, so the exponent $2$ comes from the
  classification and nothing else.
  One care taken beyond R23's wording: I did **not** claim the path is the unique extremum. Among
  rank-$r$ ADE diagrams $D_r$ has the larger Coxeter number ($2r-2$ against $r+1$), so it is the
  worse configuration; the paper states $h\le2r-2$, which is what the $\Theta(r^{-2})$ rate needs,
  and names the path as the typical case.
* **`prop:capC`'s citations point at the adopted successors** (`conj:capC` 5.29 first,
  `prob:flatH` 5.30 for odd layers), and the text no longer says the companion poses the refuted
  statement.
* New bibliography entry `CGSS` (Cameron--Goethals--Seidel--Shult, J. Algebra 43 (1976) 305--327).

**Final build: 25 pages, 0 errors / 0 warnings / 0 over- or underfull boxes / 0 undefined
references, pure ASCII.**


## 8. Fourth pass (coordinator's messages of ~20:40 and ~21:00)

### $\S4$: the algebraic section now reopens rather than closes

* **Theorem 4.11 (R29), reproved here in full.** $I(\Sigma_r(X_n))_d=0$ for all $d\le2r$, hence
  $\mathrm{cdeg}_r(\psi)\ge2r+1$ whenever $\chi(\psi)>r$. I reconstructed the whole argument
  rather than quoting it, so the printed proof does not depend on R24's pending adversarial check
  of R29's derivation. Induction on the variable support $S$ of a monomial: for $\abs S\le r$
  every vector on $S$ is $r$-sparse; for $r<\abs S=k\le d\le2r$, a monomial $\alpha$ of full
  support has at least $2k-d$ coordinates of multiplicity one (from $\sum(\alpha_x-1)=d-k$), and
  $2(k-r)\le2k-d$ **is** the hypothesis $d\le2r$, so $p=k-r$ disjoint pairs of multiplicity-one
  coordinates exist; substituting $v_{b_u}=\mu_uv_{a_u}$, $\mu_u\in\mu_4$, gives a vector of
  rank $p+(k-2p)=r$, and averaging against the character $\prod\mu_u^{-1}$ while reading off
  $\prod v_{a_u}^2\prod_{\rm free}v_x^{\alpha_x}$ isolates $\alpha$ exactly (both pair exponents
  are forced to $1$ by $\alpha'_{a_u}+\alpha'_{b_u}=2$ with $\alpha'\ge1$).
* Theorem 4.12 recast: exponential **only** at slack $O(1)$; at constant slack ratio the degree is
  exactly $2r+1$. The $\beta_r$ comparison and the sentence "the growth is faster than the theorem
  explains" are gone, and the text records that R24's Conjecture 6 evidence is void.
* Proposition 4.13: $\mathrm{cdeg}_r(\psi)>d\iff\psi^{\odot d}\in\mathrm{span}\{v^{\odot d}\}$,
  one line from Prop. 4.7 (closedness). SoS retired on principle, not on SDP size.
* New closing subsection: **degree is not the obstruction**; a flattening at constant slack ratio
  needs $\rho\ge2$, so R18's Question R18.1 is unobstructed there, and what remains is
  **naturality** (Thms 4.2 and 4.6). Plus the free one-liner: $\{\abs x=2\}=\{\abs x\ \text{even}\}
  \cap\{\sum_{i<j}x_ix_j=1\}$ for $n\le5$, so $D^n_2=\frac12\bone_{\rm even}-\frac12(-1)^{e_2}
  \bone_{\rm even}$ and $\chi\le2$ --- exactly the range $n\le k+3$.

### $\S8$: the ADE framing withdrawn, replaced by realisability

* **Proposition 8.9 (R30), proved here.** The admissible class is Kronecker-closed with
  $\lambda_{\min}$ multiplicative; $G_3=I+\frac12A(C_3,e^{3i\pi/4})$ has
  $\lambda_{\min}=1-\cos\frac\pi{12}=0.0340742$ (I re-derived the gain-triangle spectrum
  $2\cos((\phi+2\pi j)/3)$), so $\lambda_{\min}(G_3^{\otimes k})=r^{-3.0762}$ at $r=3^k$ and
  $\inf r^2\lambda_{\min}=0$. **The matrix relaxation is false.** Stated explicitly as refuting the
  relaxation and *not* Conjecture 8.10.
* Theorem 8.8 keeps the true part (top scale, $\mu_4$ gains, moduli $\frac12$ or $0$), quoted from
  R30 with the realification outline; the $\zeta_8$ gauge remark and the parity-legality
  counterexample at $r=4$ are recorded.
* The section now ends on **realisability**, with the sharp equivalence
  $\beta\le2\iff\Lambda^+(V)\ge(\dim V)^{-2}$ for every rigid stabilizer-spanned $V$, and R27's
  numerics with their caveat (a search bounds an infimum from above).
* $\S7$ gains items (8) $\Sigma_r\cap L\ne\Sigma^{\rm int}_r$, witnessed by $2D^5_2$, and (9)
  neither Dynkin extremiser is realisable.

### One notation fix of my own

R27's numbers are for *straightened* families. The paper now separates $\Lambda^+$ (all families,
used in Cor. 8.6) from $\Lambda^+_{1/2}$ (overlaps $\le\frac12$, used in Thm 8.8 and the
measurements), records $\Lambda^+\le\Lambda^+_{1/2}$ and says the rates are conjectured equal.
Without this, the quoted $\Lambda^+_{1/2}(2)r^2=2.00$ would contradict $\Lambda^+(2)=1-2^{-1/2}$,
whose value is $1.17$ after scaling.

**Final build: 28 pages, 0 errors / 0 warnings / 0 over- or underfull boxes / 0 undefined
references, pure ASCII.**


## 9. Fifth pass (coordinator's message of ~21:20)

* **My $\Lambda^+/\Lambda^+_{1/2}$ split was wrong and is gone.** I had defined $\Lambda^+$ as a
  minimum over *families*; the correct object carries the maximum over stabilizer bases of the
  span, $\Lambda^+(r)=\inf_{\dim V=r}\max_{\mathcal S}\lambda_{\min}(G_{\mathcal S})$. The
  reason the maximum belongs there is now written into the paper and into Cor. 8.6's proof: every
  stabilizer basis of the span of an optimal decomposition is itself an optimal decomposition of
  the same target, so one may always pass to the best-conditioned basis. **I checked for the
  counterexample the coordinator asked for and there is none**: the natural candidate,
  $\Span\{\ket0,\ket+\}$, is all of $\C^2$ and has the orthogonal stabilizer basis
  $\ket0,\ket1$ with $\lambda_{\min}=1$, so its max-over-bases value is $1$, not $1-2^{-1/2}$.
  Nothing contradicts $\Lambda^+(2)=\frac12$. The example is now in the paper as the motivation
  for the definition, which turns the error into a useful paragraph.
* **Numerics marked entry by entry.** $r=2,3$ exhaustive and genuine; $r=4,5,6$ annealed in both
  loops (the $r=6$ entry single-seed), hence not one-sided, since an infimum of a maximum is biased
  upward by a heuristic outer search and downward by a heuristic inner one. The text now says the
  apparent increase is a statement about the search.
* **Layer calibration.** Added: $\chi(D^n_k)=\Omega(n^{k/(1+\beta)})$, so at $\beta=3/2$ layer 5
  returns exactly $2$ --- the record, no gain --- and layer 6 returns $2.4$. Layer 6 is named as
  the honest target; layer 5 is stated to be live only at $\beta=1.0458$ and is not assumed.
* **Pending flag dropped on Theorem 4.11** (two independent derivations plus R26's $\F_{65537}$
  certificate). **Theorem 8.8 relabelled "quoted from a sketch"**, with the missing step named:
  that the least eigenvalue over an arbitrary system of $2r$ independent roots is bounded below by
  its value on a simple system.
* Renumbering re-applied (`conj:capC` 5.31, `prob:flatH` 5.32) and the four new `Dicke` citations
  added (Thm 7.29, Prop. 7.28, Rem. 5.28, Prop. 5.29).

**Final build: 29 pages, 0 errors / 0 warnings / 0 over- or underfull boxes / 0 undefined
references, pure ASCII.**


## 10. Sixth pass (coordinator's message of ~21:45)

* **Theorem 8.8 is no longer quoted from a sketch.** I re-read `30-zeta8.md` $\S6$ and its audit
  notes $\S6.1$ against the step I had isolated. It is addressed, and the resolution is *better*
  than the statement I asked for: after realifying to a rank-$2r$ even lattice and splitting into
  root-lattice components, one needs only a per-type bound --- $\det\ge1$ plus AM--GM for
  $E_{6,7,8}$ (giving $3.02\cdot10^{-3}$), Fiedler for $A_n$, Fiedler plus an unbalanced-cycle
  gain-Laplacian lemma for $D_n$ --- so "an arbitrary system of $2r$ independent roots is worse
  than a simple system", which I could not see how to prove and which would have been false-ish to
  assume, is never needed. The paper now carries the explicit constant
  $\frac2{9(2r+1)^2}$ ($r\ge6$), an outline following the real proof, and a sentence saying that
  this closes the gap an earlier draft flagged.
* **Proposition 8.11 (the sharp target) is stated with its ingredients**, one verified and the join
  flagged, per instruction: (a) rigid $V$ has exactly $\dim V$ stabilizer rays, so its basis is
  unique up to phases, $\det$-maximality is vacuous and $\Lambda^+(V)=\lambda_{\min}(G_V)$;
  (b) rigid subspaces tensorise exactly. I verified the no-constant-to-spare direction
  ($(1-\eta)^k\to0$) and quote the restriction of the infimum to rigid $V$.
* **$\S8$'s ending is sharper and, I think, now correct.** It no longer says the rate "comes from
  realisability": realisability alone is insufficient (a genuine stabilizer $4$-tuple has
  $r^2\lambda_{\min}=0.545$, a $5$-tuple $0.437$), and what carries the theorem is
  **determinant maximality**. The satisfying part: that is precisely the passage to the best basis
  of a span which fixed my $\Lambda^+$ definition two passes ago and which licenses Cor. 8.6. The
  same step, found from two directions.
* **R24's barrier added to $\S4$'s closing subsection** so the two sections rhyme: admissibility is
  decidable and worthless three times over --- tensor-rank cap, cap of $2$ for diagonal
  certificates, and *unsound*, the internal model certifying the false $\chi(D^5_2)>2$ at degree
  $\le9$ --- while realisability carries everything and verifying it is equivalent to deciding
  $\chi\le r$. Cross-referenced to $\S7$ item (8), which is the same $D^5_2$ witness, and to the
  quadratic-level-set identity in $\S4$ that makes $\chi(D^5_2)\le2$ true.
* **$\S7$ item (9) corrected**: the Dynkin Grams *are* realisable; what fails is realisability *as
  the best basis of the span*. My earlier wording was too strong.

**Final build: 30 pages, 0 errors / 0 warnings / 0 over- or underfull boxes / 0 undefined
references, pure ASCII.**
