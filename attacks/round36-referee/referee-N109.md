# Referee N109: S1960-S1964

Referee: independent referee N109, round 36, 2026-10-30. Proof file: `attacks/round30-structure/18-block-composition.md`.
All five verdicts were written before any History section of these cards was read.

## 1. Verdicts

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S1960 | Correct | yes | Line restriction gives $F$; fixing the other blocks gives $g$ or $\mathbf 1-g$; both re-derived. AM-GM-type step trivial. |
| S1961 | Minor | yes | Theorem 4.2 re-derived. Product step wrongly says flat factors are stabilizer states; any nonzero factor keeps rank by slicing. Repaired in one line. |
| S1962 | Correct | yes | Eigenvector steps via S0400, sign at $d$ re-derived two ways, including a four-case check from S0373(2). |
| S1963 | Correct | yes | (a), (b) and the degree-2 equality family re-derived. Requires reading the empty set as a flat, the convention of S1961's Description. |
| S1964 | Correct | yes | All clauses follow: degree $\ge2$ gives an odd square, then S1961 or S1963(a); (b) by fixing blocks at $g=0$; the $\mathrm{maj}_3$ tower by $\frac12(\mathbf 1\mp h^{\otimes k})$. |

## 2. Clauses that stand

No card is Gap, Overclaimed or Wrong, so every clause of all five cards stands.

## 3. `uses` corrections

- S1960: none. S1707(b) gives the first bound, S0373(1) the second. S1486 is notation only and rightly stays in `related` (it is deprecated).
- S1961: none. S0401 is the step invoked; S0316 and S0400 are its route.
- S1962: none. S0373 is invoked for items (1) and, in the alternative check, (2).
- S1963: none.
- S1964: S1960 is listed but no sealed clause rests on it; it appears only in the Description's closing remark. Optional move to `related`. Nothing is missing.

## 4. Notes

**Convention, S1961 and S1963.** "Not an affine flat" must exclude the empty set from the non-flat sets, or $v=0$ breaks the conclusions: $u\otimes0=0$ has $\chi=0$ in S1961, and $\mathbf 1-u\otimes0=\mathbf 1$ has $\chi=1<\chi(\mathbf 1-u)+1$ in S1963(a). Likewise $g=0$ in the last clause of S1961. S1961's Description fixes this: "a set is a flat iff it is closed under $x+y+z$", which the empty set satisfies. The route's proofs use the same reading ("not a flat" yields $a,b,c$). So this is not a counterexample. S1963 carries no such sentence, so a successor would do well to say "$v\ne0$".

**S1960.** Both bounds checked. $k\ge1$ is implicit in "depending on every input". For $a_j,b_j$ with $g(a_j)=0$, $g(b_j)=1$ the map $z_j\mapsto a_j+z_j(a_j+b_j)$ is an affine embedding, and the composite is a Clifford permutation followed by coordinate slices, so S0373(1) applies and the restriction is exactly $F$. Fixing blocks $2..k$ at points where $F(\cdot,z')$ is nonconstant gives $g$ or $\mathbf 1-g$. Consistent with S1486's quantifiers.

**S1961.** Suppose $\chi(u\otimes v)=r=\chi(u)$. Slices at $a,b,c$ have rank $r$, so all $r$ slices of the terms there are nonzero. Projection of a flat is a flat, so $(s_j)_d\ne0$. On the line $\{c,d\}$ the target is $v(c)|0\rangle\otimes u$, of rank $r$, with $r$ nonzero stabilizer terms, so S0401 forces $(s_j)_d=0$. Sound. The slip is in Corollary 4.4 of the route: "flat factors are stabilizer states" fails for $T$, and the same line of the Description speaks of "stabilizer factors". Repair: for any nonzero $f$, $\chi(w\otimes f)\ge\chi(w)$ by the slice at a point of $\mathrm{supp}\,f$. Induction over the non-flat factors then gives the count; maximality of $\chi(u_{i_0})$ is not used.

**S1962.** Four distinct points follow from $a,b,c$ distinct, so the plane is genuine. Line $\{a,b\}$: target $(|0\rangle+|1\rangle)\otimes p$ of rank $r$ with $r$ nonzero terms, so S0400 with $P=X_{z_1}$ gives $(s_j)_b=(s_j)_a$; same for $c$. Sign: the support projects onto the plane, so a direction of the flat over $(1,0)$ gives the element $g_1$ with no $X_{z_2}$. Then $s_{(1,z_2)}=\epsilon(-1)^{\beta z_2}Ps_{(0,z_2)}$ and the ratio at $d$ is $(-1)^\beta$. Independent check by S0373(2) on $u=(|0\rangle+|1\rangle)\sigma$, $v=|0\rangle\sigma+|1\rangle\tau$, $v=\mu(P_{z_2}\otimes P_X)u$: the cases $P_{z_2}=I,X$ give $\tau=\sigma$, and $Z,XZ$ give $\tau=-\sigma$.

**S1963.** (a) $A+B=\mathbf 1-u$, $A-B=\mathbf 1$ give $B=-u/2$, $A=\mathbf 1-u/2$. Since $u\ne0,\mathbf 1$, $A$ has moduli $1$ and $\frac12$, hence $\chi(A)\ge2$ and $r\ge\chi(u)+2$, against $r\le\chi(u)+1$. (b) Slices checked for both values of $c$; $A=\frac12\mathbf 1$, $B=\pm\frac12h$ give $R\ge1+\chi(h)$, and $g=\frac12(\mathbf 1-h)$, $\mathbf 1-g=\frac12(\mathbf 1+h)$ give the reverse. Equality family: $t=\frac12(\mathbf 1-(-1)^ch\otimes h)$, $h=(-1)^q$ stabilizer, $\chi(g)=\chi(\mathbf 1-g)=2$. For $\mathrm{maj}_3$ both level sets are non-planar 4-sets (their sums are $111$). Sanity: $u=\delta_{11}$, $v=\mathbf 1_V$ with $|V|=3$ gives a 13-point set, rank $3$ in S0589's list, matching the bound $\chi(\mathbf 1-u)+1=3$.

**S1964.** Non-affine implies some second derivative nonzero, so an odd-weight square, of weight 1 or 3. Weight 1: $G_a\otimes G_b$, S1961, both orders give the $\max$ clause. Weight 3: $\mathbf 1-G_a\otimes G_b$, S1963(a) with $u=G_a$. $\chi^\pm(g)\ge2$ makes both $g$, $\mathbf 1-g$ non-flat. $k'$ clause: S1961's product form. $\chi(F)\ge2$ implies $\deg F\ge2$ since degree $\le1$ gives a flat indicator. (b): fix blocks $3..k$ at $g=0$, then S1963(b); equality in $\chi(F\circ g)\ge R$ forces $\chi(t)=R$. $\mathrm{maj}_3$: $F\circ g=\frac12(\mathbf 1-(-1)^ch^{\otimes k})$ has rank $\le2$, every $k\ge2$, $\chi(F)=1$.

## 5. Flags outside the batch

- S1965 does not exist in `ledger/cards/`, yet S1961 and S1963 cite `[[S1965]]` in Evidence; it is a dangling link and no proof rests on it.
- S1964's Evidence cites "route 18's table (Section 2)", but Sections 2, 6, 7 of the route file are "(to fill)" and Section 3 has a method and no table. Evidence only, no sealed clause rests on it.
- S1961's Description cites S0589 for $\chi(u'\otimes u')=3$; S0589 is deprecated, superseded by S1860. Sharpness remark only.
- Route file header still reads "in progress"; proved sections are complete, the rest is unfinished.
