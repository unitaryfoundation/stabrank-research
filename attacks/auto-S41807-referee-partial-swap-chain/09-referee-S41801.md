# Referee report: S41801 (compatible planar raw-tensor prices)

Referee task: check that every clause of the `## Statement` of S41801 is exactly a
consequence of the stated theorems of the preprint "Euclidean geometry in the
asymptotic spectrum of tensors" (openai/math, commit 3344da5, LaTeX sources
`main.tex`, `intro.tex`, `prices.tex`), specialised to the plane $K=\mathbb R^2$ and
the field $k=\mathbb C$. **The preprint's proofs were NOT checked.** This report
only compares statements and definitions.

## Statement under review

There is a price $P(T;x)$ for every nonzero complex tensor $T$ with indices at a
finite list of sites $x$ in the plane. $W(S)$ is the semiperimeter of the convex
hull of a finite planar $S$ (segment length if collinear, $0$ for a singleton). On
any finite $S$ of positive diameter containing the sites there is a spectral point
$F_S$ as in S41561 with $P(T;x)=W(S)\log_2F_S(T)$. Evaluation groups indices at one
site and adds one-dimensional factors at unused sites. Enlarging $S$ preserves $P$.
$\Delta_A(2)$ on a nonempty $A$ has price $W(A)$; a binary wire between $a,b$ has
price $\|a-b\|_2$. Congruent placements have equal price; scaling by $\eta>0$
multiplies the price by $\eta$.

## Preprint statements matched

- `intro.tex` l.39-43, Theorem `thm:main` (first theorem of Section 1, i.e. Theorem
  1.1): "Let $k$ be any field and $K$ any real Hilbert space. There is a compatible
  assignment $H(T;x)$ ..." to every tensor and every placement in $K$.
- Part (1), l.45-47: "A binary wire between $u$ and $v$ costs $\|u-v\|$", and
  $H(\Delta_S(q))=W(S)\log_2 q$ for every nonempty finite $S\subset K$, $q\ge1$.
- Part (2), l.48-53: for finite $S$ of positive diameter "there is a spectral point
  $F_S$ such that $H(T;x)=W(S)\log_2 F_S(T)$"; group indices at each site and
  "adjoin a one-dimensional factor at each unused site"; "enlarging $S$ leaves
  $H(T;x)$ unchanged".
- Part (3), l.54-56: for nonzero $T$ the price "depends on $x$ only through the
  labeled distances", and $H(T;tx)=tH(T;x)$ for $t\ge0$.
- $W$: `intro.tex` l.25-35: mean width of the hull, normalised so a segment gets its
  length, singleton $0$, equivalently $W(S)=\sqrt{2\pi}\,\mathbb E\max_{s\in S}\langle g,s\rangle$.
  l.87-88: for planar polygonal hulls the value per bit "is half the hull's perimeter".
- Spectral point: `prices.tex` l.9-12, 23-27: on a finite set $J$ of at least two
  parties, finite-dimensional spaces, restriction by local linear maps, $F\ge0$,
  "preserves $0$ and $1$, is monotone under restriction", multiplicative under
  $\otimes$ and additive under $\oplus$ (both taken party by party).
- Price of a nonzero tensor, placements, $H(0)=-\infty$: `prices.tex` l.29-31,
  64-66, 84-85.

## Clause-by-clause comparison

1. *Existence of one price $P$ on all nonzero complex planar placements.* Theorem
   main with $k=\mathbb C$, $K=\mathbb R^2$ gives $H$ on all tensors; restricting to
   nonzero $T$ only drops $H(0)=-\infty$. For nonzero $T$, $1\le T$ (`prices.tex`
   l.21) gives $F_S(T)\ge1$, so $P$ is finite and $\ge0$. **Match.**
2. *Semiperimeter convention.* The paper's $W$ is the first intrinsic volume. Check
   (independent of the paper's proofs): with $h$ the support function of the hull,
   $\sqrt{2\pi}\,\mathbb E\,h(g)=\sqrt{2\pi}\,\mathbb E|g|\cdot\frac1{2\pi}\int_0^{2\pi}h(\theta)\,d\theta
   =\sqrt{2\pi}\sqrt{\pi/2}\cdot\frac{\mathrm{per}}{2\pi}=\mathrm{per}/2$ by Cauchy's
   formula, for a planar hull with nonempty interior. For collinear $S$ with endpoints
   $a,b$: $\max(\langle g,a\rangle,\langle g,b\rangle)=\langle g,a\rangle+\langle g,b-a\rangle^+$,
   expectation $\|b-a\|/\sqrt{2\pi}$, so $W=\|b-a\|$, which is the semiperimeter of
   the degenerate hull. Singleton: $W=0$ (l.31). **Match**, including both
   degenerate conventions.
3. *$P(T;x)=W(S)\log_2F_S(T)$ on any finite $S\supseteq\{x_i\}$ of positive
   diameter.* Part (2) verbatim. **Match.**
4. *Evaluation convention.* Part (2), l.50-51 verbatim. **Match.**
5. *Enlarging $S$ preserves $P$.* Part (2), l.52-53 verbatim. In the card this is
   already implied by having one $P$ for all $S$; harmless. **Match.**
6. *$\Delta_A(2)$ has price $W(A)$.* Part (1) with $q=2$, $\log_2 2=1$; $A$ nonempty
   (finite is implicit in the finite tensor product). The card's $\sum_{i=0}^1$
   versus the paper's $\sum_{j=1}^q$ is only a relabelling of the basis.
   Singleton $A$: a nonzero local vector, price $0=W(A)$, consistent with
   `prices.tex` l.39-40, 84-85. **Match.**
7. *Wire price $\|a-b\|_2$.* Part (1), first sentence, directly; for $a\ne b$ also
   the case $A=\{a,b\}$ of clause 6 since $W$ of a segment is its length. For $a=b$
   the "in particular" derivation from clause 6 does not literally apply (the wire
   has two indices at one site, $\Delta_{\{a\}}(2)$ one), but part (1) and
   `prices.tex` l.42-43, 73-74 give price $0$. **Match.**
8. *Congruence invariance.* Part (3): for nonzero $T$, $H$ depends only on the
   labeled distances $\|x_i-x_j\|$. A congruence of $\mathbb R^2$ (reflections
   included) preserves every labeled distance. **Match.**
9. *Scaling by $\eta>0$.* Part (3), $t=\eta>0$, scaling about the origin; by
   clause 8 the centre of scaling is immaterial. **Match.**

## Use of S41561

S41561 defines a spectral point on a finite party set $S$, $|S|\ge2$, over $\mathbb C$:
finite-dimensional local spaces, restriction by local linear maps, $\oplus$ and
$\otimes$ party by party, $\phi\ge0$, monotone, $\phi(0)=0$, $\phi(1)=1$ for the scalar
tensor, additive and multiplicative. This is the preprint's definition (`prices.tex`
l.9-27) with $k=\mathbb C$; the preprint's "1" is $\Delta_J(1)$, the scalar tensor.
"Positive diameter" forces $|S|\ge2$, as S41561 requires. **Match.**

## Issues

- Minor (wording): clause 7's "In particular" is literally derived from clause 6
  only for $a\ne b$; the $a=b$ case holds by part (1) itself. No change needed.
- Minor (citation): the theorem number 1.1 was inferred from the source (first
  theorem environment in Section 1, label `thm:main`); the compiled PDF numbering
  was not viewed.
- Minor (scope): the card omits the paper's $t=0$ case of scaling and the zero
  tensor; these are restrictions, not errors.
- Not checked: any proof in the preprint, including the existence of spectral flats
  (Theorem `thm:flats`) on which Theorem main rests.

No essential issue: every clause is a direct specialisation of Theorem 1.1(1)-(3)
and the definitions in Section 2.1-2.2 of the preprint.

Verdict: Correct (matches the preprint statement; preprint proofs not checked)
